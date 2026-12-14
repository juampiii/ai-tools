"""Runs the refine-feature graph on a scenario with a simulated product owner.

Usage: python run_graph.py <scenario> <run> [label]

The label names the variant ("graph" by default), to keep the results of several versions.
"""

import json
import sys
import time
from uuid import uuid4

from common import RESULTS, load_scenario, simulated_reply, write_summary
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from devflow.refine_feature.graph import build_graph
from devflow.shared.claude_cli_client import ClaudeCliLlmClient
from devflow.shared.story_store import FileStoryStore
from devflow.shared.tracker import Card, CardDetails

MAX_INTERRUPTS = 12


class StaticTracker:
    def __init__(self, title: str) -> None:
        self._title = title

    def get_card(self, card_id: int) -> Card:
        return Card(id=card_id, title=self._title, type="Issue")

    def get_card_details(self, card_id: int) -> CardDetails:
        # The scenarios give the tracker context as extra text, the same as to the skill.
        return CardDetails()


def main(scenario_name: str, run: str, label: str = "graph") -> None:
    scenario = load_scenario(scenario_name)
    out = RESULTS / scenario_name / f"{label}-{run}"
    out.mkdir(parents=True, exist_ok=True)

    graph = build_graph(
        StaticTracker(scenario["title"]),
        ClaudeCliLlmClient(),
        FileStoryStore(out),
        InMemorySaver(),
        language="Spanish",
    )
    config = {"configurable": {"thread_id": str(uuid4())}}
    started = time.time()
    result = graph.invoke(
        {
            "card_id": scenario["card_id"],
            # "titleonly" measures the graph with nothing but the title of the work item.
            "extra_context": "" if label.startswith("titleonly") else scenario["context"],
            "overwrite": True,
        },
        config,
    )

    replies = 0
    asked: list[int] = []
    log: list[dict] = []
    for _ in range(MAX_INTERRUPTS):
        if "__interrupt__" not in result:
            break
        payload = result["__interrupt__"][0].value
        if payload["kind"] == "close":
            result = graph.invoke(Command(resume={"action": "close"}), config)
            continue
        listing = "\n".join(
            f"{i['id']}. {i['question']} | proposal: {i['proposal'] or 'none'}"
            for i in payload["items"]
        )
        text = simulated_reply(scenario["facts"], listing, asked)
        log.append({"round": payload["round"], "questions": listing, "reply": text})
        replies += 1
        result = graph.invoke(Command(resume={"action": "reply", "text": text}), config)

    (out / "log.json").write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")
    usage = result.get("usage", [])
    story = out / str(scenario["card_id"]) / "story.en.md"
    write_summary(
        out,
        {
            "variant": label,
            "scenario": scenario_name,
            "run": run,
            "closed": result.get("outcome") == "ready",
            "outcome": result.get("outcome"),
            "error": result.get("error"),
            "interactions": replies,
            "questions": sum(asked),
            "calls": len(usage),
            "seconds": round(time.time() - started, 1),
            "input_tokens": sum(u["input_tokens"] for u in usage),
            "output_tokens": sum(u["output_tokens"] for u in usage),
            "cost": round(sum(u["cost"] for u in usage), 4),
            "story": str(story.relative_to(out)) if story.exists() else None,
            "by_node": usage,
        },
    )
    print(f"{label} {scenario_name} {run}: closed={result.get('outcome') == 'ready'}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
