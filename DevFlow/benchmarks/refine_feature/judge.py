"""Scores each generated story against the scenario facts, one story at a time.

Usage: python judge.py
The judge does not see which variant wrote the story.
"""

import json

from common import RESULTS, load_scenario

from devflow.shared.claude_cli_client import ClaudeCliLlmClient

SCHEMA = {
    "type": "object",
    "properties": {
        "facts": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"id": {"type": "integer"}, "covered": {"type": "boolean"}},
                "required": ["id", "covered"],
            },
        },
        "invented": {"type": "array", "items": {"type": "string"}},
        "technical": {"type": "boolean"},
        "clarity": {"type": "integer"},
        "testable": {"type": "integer"},
        "complete": {"type": "integer"},
    },
    "required": ["facts", "invented", "technical", "clarity", "testable", "complete"],
}

RUBRIC = """\
You are a strict reviewer of a user story written by an assistant for a product owner.
Below are the context the assistant had, the numbered facts the product owner confirmed, and
the story. Judge only what is written.

1. "facts": for each numbered fact, say whether the story states it (same meaning).
2. "invented": list every business rule, criterion or decision in the story that is NOT
   supported by the context or by the facts. Explicit exclusions under "Out of scope" and
   open questions are not inventions. Return an empty list if there is none.
3. "technical": true if the story has technical content (endpoints, tables, architecture).
4. "clarity", "testable", "complete": integers from 1 to 5. Clarity: easy to read and
   unambiguous. Testable: each criterion describes an observable result. Complete: it has
   the user story, context, business rules, criteria for the happy path, errors and edge
   cases, and out of scope.
"""


def numbered_facts(facts: str) -> list[str]:
    return [line[2:].strip() for line in facts.splitlines() if line.startswith("- ")]


def main() -> None:
    llm = ClaudeCliLlmClient(timeout=600)
    for summary_path in sorted(RESULTS.glob("*/*/summary.json")):
        folder = summary_path.parent
        judge_path = folder / "judge.json"
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        if judge_path.exists() or not summary.get("story"):
            continue

        scenario = load_scenario(summary["scenario"])
        facts = numbered_facts(scenario["facts"])
        story = (folder / summary["story"]).read_text(encoding="utf-8")
        listing = "\n".join(f"{i}. {fact}" for i, fact in enumerate(facts, start=1))
        prompt = (
            f"{RUBRIC}\n# Context\n{scenario['context']}\n\n# Facts\n{listing}\n\n"
            f"# Story\n{story}\n\nAnswer with JSON only."
        )
        response = llm.complete(prompt, "VeryHigh", SCHEMA)
        data = json.loads(response.response)
        covered = sum(1 for f in data["facts"] if f["covered"])
        data["facts_total"] = len(facts)
        data["facts_covered"] = covered
        judge_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        print(
            f"{folder.parent.name}/{folder.name}: {covered}/{len(facts)} facts, "
            f"{len(data['invented'])} invented"
        )


if __name__ == "__main__":
    main()
