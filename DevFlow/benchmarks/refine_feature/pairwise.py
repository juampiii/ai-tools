"""Blind head-to-head: a judge compares the two stories of the same scenario and run.

Usage: python pairwise.py
Every pair is judged twice, swapping the order, to cancel the position bias.
"""

import json
from concurrent.futures import ThreadPoolExecutor

from common import RESULTS, load_scenario

from devflow.shared.claude_cli_client import ClaudeCliLlmClient

CRITERIA = ["fidelity", "clarity", "usefulness", "overall"]
SCHEMA = {
    "type": "object",
    "properties": {
        **{c: {"type": "string", "enum": ["A", "B", "tie"]} for c in CRITERIA},
        "reason": {"type": "string"},
    },
    "required": [*CRITERIA, "reason"],
}
RUBRIC = """\
Two assistants refined the same work item with the same product owner and each wrote a user
story. Below are the context they had, the facts the product owner knows and both stories.
Say which story is better ("A", "B" or "tie") for:
- "fidelity": says what the facts say, without missing or inventing rules.
- "clarity": easy to read and unambiguous for a business reader.
- "usefulness": a developer could plan the work from it with fewer questions.
- "overall": the one you would rather put in the backlog.
Ignore differences of headings or layout that do not change how good the story is. Do not
prefer a story only because it is longer. "reason": two sentences at most.
"""


def judge(task: tuple[str, str, str]) -> None:
    scenario_name, run, order = task
    out = RESULTS / "pairwise" / f"{scenario_name}-{run}-{order}.json"
    if out.exists():
        return
    stories = {}
    for variant in ("graph", "skill"):
        folder = RESULTS / scenario_name / f"{variant}-{run}"
        summary = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
        if not summary.get("story"):
            return
        stories[variant] = (folder / summary["story"]).read_text(encoding="utf-8")
    first, second = ("graph", "skill") if order == "gs" else ("skill", "graph")
    scenario = load_scenario(scenario_name)
    prompt = (
        f"{RUBRIC}\n# Context\n{scenario['context']}\n# Facts\n{scenario['facts']}\n"
        f"# Story A\n{stories[first]}\n\n# Story B\n{stories[second]}\n"
    )
    llm = ClaudeCliLlmClient(timeout=600)
    data = json.loads(llm.complete(prompt, "VeryHigh", SCHEMA).response)
    names = {"A": first, "B": second, "tie": "tie"}
    data.update({c: names[data[c]] for c in CRITERIA})
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{scenario_name} {run} {order}: overall={data['overall']}", flush=True)


def main() -> None:
    tasks = []
    for path in sorted(RESULTS.glob("*/graph-*/summary.json")):
        scenario, run = path.parent.parent.name, path.parent.name.split("-")[1]
        if (RESULTS / scenario / f"skill-{run}" / "summary.json").exists():
            tasks += [(scenario, run, "gs"), (scenario, run, "sg")]
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(judge, tasks))


if __name__ == "__main__":
    main()
