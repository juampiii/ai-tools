"""Writes the holdout scenarios with a model that sees only the format of an old scenario.

Usage: python make_holdout.py
"""

import json

from common import SCENARIOS

from devflow.shared.claude_cli_client import ClaudeCliLlmClient

SCHEMA = {
    "type": "object",
    "properties": {
        "card_id": {"type": "integer"},
        "title": {"type": "string"},
        "context": {"type": "string"},
        "facts": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["card_id", "title", "context", "facts"],
}

TOPICS = {
    "holdout1": "keeping a history of what the household cooked and rating those meals",
    "holdout2": "using the shopping list in the supermarket with no network connection",
    "holdout3": "keeping track of what is in the pantry and when it expires",
    "holdout4": "sending a recipe to someone who is not part of the household",
    "holdout5": "importing a recipe from a web page",
    "holdout6": "reminding someone to prepare something ahead for a planned meal",
    "holdout7": "adjusting a recipe and its ingredients to a different number of people",
    "holdout8": "downloading and deleting the data of a person who leaves the app",
}


def main() -> None:
    llm = ClaudeCliLlmClient(timeout=600)
    example = SCENARIOS / "normal"
    for name, topic in TOPICS.items():
        folder = SCENARIOS / name
        if folder.exists():
            continue
        prompt = (
            "Write a test scenario for a household meal planning app, about this topic: "
            f"{topic}. It has a tracker extract (context) with only a title for the work item, "
            "and the confirmed business facts that only the product owner knows (9 to 12 "
            "short, self-contained sentences in English, no technical content; include who can "
            "do what, limits, errors, edge cases and what is out of scope). The context must "
            "not give away the facts. Follow the format of this example.\n\n# Example context\n"
            f"{(example / 'context.md').read_text(encoding='utf-8')}\n# Example facts\n"
            f"{(example / 'facts.md').read_text(encoding='utf-8')}"
        )
        data = json.loads(llm.complete(prompt, "VeryHigh", SCHEMA).response)
        folder.mkdir()
        (folder / "scenario.json").write_text(
            json.dumps({"card_id": data["card_id"], "title": data["title"], "level": name}),
            encoding="utf-8",
        )
        (folder / "context.md").write_text(data["context"].strip() + "\n", encoding="utf-8")
        facts = "".join(f"- {fact.lstrip('- ').strip()}\n" for fact in data["facts"])
        (folder / "facts.md").write_text(facts, encoding="utf-8")
        print(f"{name}: #{data['card_id']} {data['title']} ({len(data['facts'])} facts)")


if __name__ == "__main__":
    main()
