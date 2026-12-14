"""Runs the refine-feature skill through `claude -p` with a simulated product owner.

Usage: python run_skill.py <scenario> <run>
The skill is the user-level `refine-feature` skill, as it would be used in a real session.
"""

import json
import shutil
import sys
import tempfile
import time
from pathlib import Path

from common import RESULTS, claude, load_scenario, simulated_reply, token_counts, write_summary

MAX_REPLIES = 6  # the same budget as the six rounds of the graph
CLOSE_NOW = (
    "Quiero parar aquí: guarda ya la historia final con lo confirmado y deja lo demás como "
    "preguntas abiertas."
)
SKILL_FLAGS = [
    "--model",
    "sonnet",
    "--allowedTools",
    "Read Write Edit Glob Grep",
    "--disallowedTools",
    "Bash PowerShell",
]


def first_prompt(scenario: dict) -> str:
    return (
        f"/refine-feature {scenario['card_id']} {scenario['title']}\n\n"
        "Háblame en español y escribe la historia en inglés.\n\n"
        "Notes for this run: the repository does not use story branches, so save in the "
        "current folder (docs/stories). Run only the refinement; do not commit, push or open "
        "pull requests. There is no tracker access; this is the tracker information:\n\n"
        + scenario["context"]
    )


def find_story(out: Path) -> Path | None:
    return next(out.glob("docs/stories/*/story.*.md"), None)


def main(scenario_name: str, run: str) -> None:
    scenario = load_scenario(scenario_name)
    out = RESULTS / scenario_name / f"skill-{run}"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    # The skill works outside any repository: inside one it saves at the repository root and
    # sees its git status.
    work = Path(tempfile.mkdtemp(prefix="bench-skill-"))

    turns: list[dict] = []
    log: list[dict] = []
    session_id = None
    prompt = first_prompt(scenario)
    started = time.time()
    closed = False
    asked: list[int] = []
    replies = 0
    for turn in range(1, MAX_REPLIES + 3):
        extra = SKILL_FLAGS + (["--resume", session_id] if session_id else [])
        data = claude(prompt, work, extra)
        session_id = data["session_id"]
        inputs, outputs = token_counts(data)
        turns.append(
            {
                "turn": turn,
                "input_tokens": inputs,
                "output_tokens": outputs,
                # total_cost_usd of a resumed session is cumulative.
                "cost_so_far": data.get("total_cost_usd", 0.0),
            }
        )
        story = find_story(work)
        if story and "Ready for technical planning" in story.read_text(encoding="utf-8"):
            closed = True
            break
        if turn == MAX_REPLIES + 2:
            break
        question = str(data.get("result", ""))
        if replies < MAX_REPLIES:
            prompt = simulated_reply(scenario["facts"], question, asked)
            replies += 1
        elif prompt != CLOSE_NOW:
            prompt = CLOSE_NOW
        else:
            break
        log.append({"round": turn, "questions": question, "reply": prompt})

    if (work / "docs").exists():
        shutil.copytree(work / "docs", out / "docs")
    shutil.rmtree(work, ignore_errors=True)
    (out / "log.json").write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")
    story = find_story(out)
    write_summary(
        out,
        {
            "variant": "skill",
            "scenario": scenario_name,
            "run": run,
            "closed": closed,
            "interactions": replies,
            "questions": sum(asked),
            "calls": len(turns),
            "seconds": round(time.time() - started, 1),
            "input_tokens": sum(t["input_tokens"] for t in turns),
            "output_tokens": sum(t["output_tokens"] for t in turns),
            "cost": round(turns[-1]["cost_so_far"], 4),
            "story": str(story.relative_to(out)) if story else None,
            "by_turn": turns,
        },
    )
    print(f"skill {scenario_name} {run}: closed={closed}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
