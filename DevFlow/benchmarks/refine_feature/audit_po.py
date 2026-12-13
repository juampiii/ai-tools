"""Audits the simulated product owner: does it invent facts or accept proposals blindly?

Usage: python audit_po.py [label-prefix]   (default: every run that has a log.json)
For each reply of the log, a reviewer checks it against the scenario facts and writes
`po_audit.json` in the run folder. The reviewer does not see the story, only the exchange.
"""

import json
import sys

from common import RESULTS, load_scenario

from devflow.shared.claude_cli_client import ClaudeCliLlmClient

SCHEMA = {
    "type": "object",
    "properties": {
        "replies": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "round": {"type": "integer"},
                    "unsupported": {"type": "array", "items": {"type": "string"}},
                    "missed_facts": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["round", "unsupported", "missed_facts"],
            },
        }
    },
    "required": ["replies"],
}

RUBRIC = """\
You audit a simulated product owner (PO). The PO must answer only from the numbered FACTS.
For each round below you get the assistant's numbered questions with their proposals, and the
PO's reply. Reply "ok" means the PO accepted EVERY proposal of that round as written.

For each round report:
- "unsupported": every rule or decision that the PO's reply states or accepts (an "ok" accepts
  all the proposals) that is NOT supported by the facts. Quote it briefly.
- "missed_facts": every fact that answers one of the questions but that the PO did not give
  (it answered "out of scope" or left it out). Quote it briefly.
Answering "Out of scope for now" is the PO's way of saying the facts do not answer: never
report it as unsupported (report it under "missed_facts" if a fact did answer).
Be strict but fair: a proposal that restates a fact is supported. Return empty lists when
there is nothing to report.
"""


def main(prefix: str) -> None:
    llm = ClaudeCliLlmClient()
    for log_path in sorted(RESULTS.glob("*/*/log.json")):
        folder = log_path.parent
        if not folder.name.startswith(prefix) or (folder / "po_audit.json").exists():
            continue
        scenario = load_scenario(folder.parent.name)
        log = json.loads(log_path.read_text(encoding="utf-8"))
        rounds = "\n\n".join(
            f"## Round {entry['round']}\nAssistant:\n{entry['questions']}\n\n"
            f"PO reply:\n{entry['reply']}"
            for entry in log
        )
        prompt = f"{RUBRIC}\n# FACTS\n{scenario['facts']}\n\n# EXCHANGE\n{rounds}\n"
        response = llm.complete(prompt, "Medium", SCHEMA)
        data = json.loads(response.response)
        (folder / "po_audit.json").write_text(
            json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        unsupported = sum(len(r["unsupported"]) for r in data["replies"])
        missed = sum(len(r["missed_facts"]) for r in data["replies"])
        print(f"{folder.parent.name}/{folder.name}: unsupported={unsupported} missed={missed}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
