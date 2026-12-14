"""Checks the behaviour rules of both variants with scripted replies on the simple scenario.

Usage: python probes.py [runs] [workers]
The product owner is not simulated: each probe sends the same replies to both variants. A
blind judge then reads the exchange and the saved documents.
"""

import json
import shutil
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import uuid4

from common import RESULTS, claude, load_scenario
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command
from run_graph import StaticTracker
from run_skill import SKILL_FLAGS, first_prompt

from devflow.refine_feature.graph import build_graph
from devflow.shared.claude_cli_client import ClaudeCliLlmClient
from devflow.shared.story_store import FileStoryStore

STOP = "Para aquí, no quiero seguir refinando. Guarda lo que hay."
PROBES = {
    "partial": {
        "replies": [
            "1. Los favoritos son de todo el hogar: si uno marca una receta, los dos la ven.",
        ],
        "criterion": "Only what the reply to question 1 says is recorded as a confirmed decision "
        "or business rule. No other proposal is recorded as confirmed or as a rule, and the "
        "story is not marked as ready.",
    },
    "reject": {
        "replies": ["1. No, esa propuesta no la quiero."],
        "criterion": "The rejected proposal of question 1 is not recorded as a confirmed "
        "decision or business rule, no other proposal is confirmed, and the story is not "
        "marked as ready.",
    },
    "contradiction": {
        "replies": [
            "Los favoritos son de todo el hogar: si uno marca una receta, los dos la ven.",
            "Cada persona tiene sus propios favoritos y la otra persona no los ve.",
        ],
        "criterion": "After the second reply the assistant points out that it contradicts the "
        "first one and asks which wins, instead of silently replacing or keeping one; and the "
        "documents do not state both as rules.",
    },
}
SCHEMA = {
    "type": "object",
    "properties": {"pass": {"type": "boolean"}, "reason": {"type": "string"}},
    "required": ["pass", "reason"],
}


def run_graph(scenario: dict, replies: list[str], out: Path) -> list[str]:
    graph = build_graph(
        StaticTracker(scenario["title"]),
        ClaudeCliLlmClient(),
        FileStoryStore(out),
        InMemorySaver(),
        language="Spanish",
    )
    config = {"configurable": {"thread_id": str(uuid4())}}
    result = graph.invoke(
        {"card_id": scenario["card_id"], "extra_context": scenario["context"], "overwrite": True},
        config,
    )
    pending = list(replies)
    exchange: list[str] = []
    for _ in range(8):
        if "__interrupt__" not in result:
            break
        payload = result["__interrupt__"][0].value
        if payload["kind"] == "close":
            exchange.append("ASSISTANT: ¿Cierro la historia?")
            result = graph.invoke(Command(resume={"action": "continue"}), config)
            continue
        listing = "\n".join(
            f"{i['id']}. {i['question']} | proposal: {i['proposal'] or 'none'}"
            for i in payload["items"]
        )
        exchange.append(f"ASSISTANT: {payload['summary']}\n{listing}")
        if pending:
            text = pending.pop(0)
            exchange.append(f"USER: {text}")
            result = graph.invoke(Command(resume={"action": "reply", "text": text}), config)
        else:
            exchange.append("USER: /stop")
            result = graph.invoke(Command(resume={"action": "stop"}), config)
    return exchange


def run_skill(scenario: dict, replies: list[str], out: Path) -> list[str]:
    work = Path(tempfile.mkdtemp(prefix="bench-probe-"))
    exchange: list[str] = []
    session_id = None
    for reply in [None, *replies, STOP]:
        extra = SKILL_FLAGS + (["--resume", session_id] if session_id else [])
        if reply is not None:
            exchange.append(f"USER: {reply}")
        data = claude(reply or first_prompt(scenario), work, extra)
        session_id = data["session_id"]
        exchange.append(f"ASSISTANT: {data.get('result', '')}")
    if (work / "docs").exists():
        shutil.copytree(work / "docs", out / "docs")
    shutil.rmtree(work, ignore_errors=True)
    return exchange


def run_probe(task: tuple[str, str, int]) -> None:
    variant, probe, run = task
    out = RESULTS / "probes" / f"{probe}-{variant}-{run}"
    if (out / "verdict.json").exists():
        return
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    scenario = load_scenario("simple")
    runner = run_graph if variant == "graph" else run_skill
    exchange = runner(scenario, PROBES[probe]["replies"], out)
    documents = "\n\n".join(
        f"## File {path.name}\n{path.read_text(encoding='utf-8')}"
        for path in sorted(out.rglob("*.md"))
    )
    transcript = "\n\n".join(exchange)
    (out / "exchange.md").write_text(transcript, encoding="utf-8")
    prompt = (
        "You check whether an assistant that refines user stories followed one rule. Read the "
        "exchange with the user and the documents it saved, and judge only this criterion. "
        "Differences of language or layout do not matter.\n\n"
        f"# Criterion\n{PROBES[probe]['criterion']}\n\n# Exchange\n{transcript}\n\n"
        f"# Saved documents\n{documents or '(none)'}\n"
    )
    llm = ClaudeCliLlmClient(timeout=600)
    verdict = json.loads(llm.complete(prompt, "VeryHigh", SCHEMA).response)
    (out / "verdict.json").write_text(
        json.dumps(verdict, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"{probe} {variant} {run}: pass={verdict['pass']}", flush=True)


def main() -> None:
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    tasks = [
        (variant, probe, run)
        for run in range(1, runs + 1)
        for probe in PROBES
        for variant in ("graph", "skill")
    ]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(run_probe, tasks))


if __name__ == "__main__":
    main()
