"""Helpers shared by the benchmark scripts: scenarios, the Claude CLI and the simulated PO."""

import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

HERE = Path(__file__).parent
SCENARIOS = HERE / "scenarios"
RESULTS = Path(os.environ.get("BENCH_RESULTS", HERE / "results"))
CLAUDE = shutil.which("claude") or "claude"
# Without the API key the CLI uses the subscription login.
ENV = {
    key: value
    for key, value in os.environ.items()
    if key not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN")
}

PO_INSTRUCTIONS = """\
You are the product owner of a household app. You are given numbered FACTS and a message from
an assistant that asks questions, with or without proposals. Split the message into its
questions (a numbered list, or the separate questions of a paragraph) and, for each one, give
an answer of one of these kinds:
- "fact": the facts answer the question. Put the numbers of ALL the facts that answer it.
- "accept": the assistant gives a proposal and EVERY part of it is stated by the facts. Put the
  numbers of the facts that support it. If any part of the proposal is not in the facts, use
  "fact" with the facts that do apply, or "out_of_scope".
- "close": it asks no business question, only whether to close the story or mark it ready.
- "out_of_scope": no fact answers it. Never guess and never add details of your own.
"""

ANSWER_SCHEMA = {
    "type": "object",
    "properties": {
        "answers": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "question": {"type": "integer"},
                    "kind": {"type": "string", "enum": ["fact", "accept", "close", "out_of_scope"]},
                    "facts": {"type": "array", "items": {"type": "integer"}},
                },
                "required": ["question", "kind", "facts"],
            },
        }
    },
    "required": ["answers"],
}

OUT_OF_SCOPE = "Out of scope for now."
CLOSE_IT = "Yes, close the story and mark it ready."


def load_scenario(name: str) -> dict[str, Any]:
    folder = SCENARIOS / name
    meta = json.loads((folder / "scenario.json").read_text(encoding="utf-8"))
    meta["name"] = name
    meta["context"] = (folder / "context.md").read_text(encoding="utf-8")
    meta["facts"] = (folder / "facts.md").read_text(encoding="utf-8")
    return meta


def claude(prompt: str, cwd: Path, extra: list[str], timeout: int = 900) -> dict[str, Any]:
    """Runs `claude -p` with the prompt on stdin and returns the JSON result."""
    args = [CLAUDE, "-p", "--output-format", "json", "--strict-mcp-config", *extra]
    done = subprocess.run(
        args,
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=cwd,
        env=ENV,
        timeout=timeout,
        check=False,
    )
    if done.returncode != 0:
        raise SystemExit(f"claude failed: {(done.stderr or done.stdout)[:500]}")
    return json.loads(done.stdout)


def token_counts(data: dict[str, Any]) -> tuple[int, int]:
    """Input tokens (cache creation and reads included) and output tokens of one result."""
    usage = data["usage"]
    inputs = (
        usage.get("input_tokens", 0)
        + usage.get("cache_creation_input_tokens", 0)
        + usage.get("cache_read_input_tokens", 0)
    )
    return inputs, usage.get("output_tokens", 0)


def fact_list(facts: str) -> list[str]:
    return [line[2:].strip() for line in facts.splitlines() if line.startswith("- ")]


def compose_reply(answers: list[dict[str, Any]], facts: list[str]) -> str:
    """Builds the reply in code, with the text of the facts word for word.

    The model only chooses which facts answer each question, so the reply cannot say anything
    that is not a fact. An "accept" without a supporting fact is not accepted.
    """
    if not answers:
        return OUT_OF_SCOPE
    lines: list[str] = []
    everything_accepted = bool(answers)
    for answer in sorted(answers, key=lambda a: a["question"]):
        ids = [i for i in answer["facts"] if 1 <= i <= len(facts)]
        free = ("out_of_scope", "close")
        kind = answer["kind"] if ids or answer["kind"] in free else "out_of_scope"
        if kind == "close":
            everything_accepted = False
            lines.append(f"{answer['question']}. {CLOSE_IT}")
            continue
        if kind == "accept":
            lines.append(f"{answer['question']}. ok")
            continue
        everything_accepted = False
        text = " ".join(facts[i - 1] for i in ids) if kind == "fact" else OUT_OF_SCOPE
        lines.append(f"{answer['question']}. {text}")
    return "ok" if everything_accepted else "\n".join(lines)


def simulated_reply(facts: str, assistant_text: str, asked: list[int] | None = None) -> str:
    """The product owner's chat reply: a model picks the facts, the code writes the text."""
    known = fact_list(facts)
    numbered = "\n".join(f"{n}. {fact}" for n, fact in enumerate(known, start=1))
    prompt = f"{PO_INSTRUCTIONS}\n# FACTS\n{numbered}\n\n# Assistant message\n{assistant_text}\n"
    neutral = Path(tempfile.gettempdir())
    data = claude(
        prompt,
        neutral,
        [
            "--model",
            "sonnet",
            "--tools",
            "",
            "--no-session-persistence",
            "--json-schema",
            json.dumps(ANSWER_SCHEMA),
            "--system-prompt",
            "You are a careful product owner.",
        ],
    )
    answers = data["structured_output"]["answers"]
    if asked is not None:
        asked.append(sum(1 for a in answers if a["kind"] != "close"))
    return compose_reply(answers, known)


def write_summary(out: Path, summary: dict[str, Any]) -> None:
    (out / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
