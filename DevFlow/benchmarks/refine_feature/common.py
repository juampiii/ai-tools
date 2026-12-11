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
RESULTS = HERE / "results"
CLAUDE = shutil.which("claude") or "claude"
# Without the API key the CLI uses the subscription login.
ENV = {key: value for key, value in os.environ.items() if key != "ANTHROPIC_API_KEY"}

PO_INSTRUCTIONS = (
    "You are the product owner of a household app. Answer in Spanish, briefly, as a chat "
    "message, to the numbered questions. Use ONLY these facts. If a question is not covered "
    "by the facts, answer that it is out of scope for now. If the assistant offers proposals "
    "and you accept ALL of them as they are, reply with exactly: ok"
)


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


def simulated_reply(facts: str, assistant_text: str) -> str:
    """The product owner's chat reply, written by a small model from the scenario facts."""
    prompt = (
        f"{PO_INSTRUCTIONS}\n\n# Facts\n{facts}\n\n# Assistant message\n{assistant_text}\n\n"
        "Reply with the chat message only."
    )
    neutral = Path(tempfile.gettempdir())
    data = claude(
        prompt,
        neutral,
        [
            "--model",
            "haiku",
            "--tools",
            "",
            "--no-session-persistence",
            "--system-prompt",
            "You are a product owner.",
        ],
    )
    return str(data["result"]).strip()


def write_summary(out: Path, summary: dict[str, Any]) -> None:
    (out / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
