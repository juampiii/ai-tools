"""Rules of the refinement that must not depend on the model: plain functions over the state."""

import json
import re
from typing import Any

from devflow.refine_feature.state import Decision, Item, RefineState
from devflow.shared.errors import ClientError

MAX_QUESTIONS = 5
OK_WORDS = {"ok", "okay", "vale", "si", "sí", "de acuerdo", "dale", "perfecto", "adelante"}
OUT_OF_SCOPE_PHRASES = {
    "fuera de alcance",
    "fuera de alcance por ahora",
    "fuera del alcance",
    "out of scope",
    "out of scope for now",
    "por ahora no",
    "lo dejamos fuera",
    "lo dejamos para mas adelante",
    "lo dejamos para más adelante",
}
STATUSES = {"confirmed", "answered", "rejected", "out_of_scope", "pending"}
OUT_OF_SCOPE_NOTE = "Out of scope for now."
_NUMBERED_LINE = re.compile(r"^\s*(\d+)\s*[.)]\s*(.+?)\s*$", re.MULTILINE)


def parse_json(raw: str) -> dict[str, Any]:
    try:
        data = json.loads(raw)
    except ValueError as exc:
        raise ClientError("The LLM answer is not valid JSON.") from exc
    if not isinstance(data, dict):
        raise ClientError("The LLM answer is not a JSON object.")
    return data


def _clean(text: str) -> str:
    return re.sub(r"[.!¡,;:\s]+$", "", re.sub(r"^[¡\s]+", "", text.lower()))


def is_plain_ok(text: str) -> bool:
    """True when the whole reply is an "ok": it then confirms every proposal of the round."""
    return _clean(text) in OK_WORDS


def is_plain_out_of_scope(text: str) -> bool:
    """True when the whole reply only says "out of scope": it applies to every open question."""
    return _clean(text) in OUT_OF_SCOPE_PHRASES


def parse_numbered(text: str) -> dict[int, str]:
    """The lines of the reply that start with a question number ("2. text")."""
    return {int(number): line for number, line in _NUMBERED_LINE.findall(text)}


def classify_trivial(items: list[Item], text: str) -> dict[int, dict[str, Any]]:
    """Reads in code the numbered lines that are only an "ok" or only "out of scope"."""
    known = {item["id"] for item in items}
    entries: dict[int, dict[str, Any]] = {}
    for number, line in parse_numbered(text).items():
        if number not in known:
            continue
        if is_plain_ok(line):
            entries[number] = {"id": number, "status": "confirmed", "answer": None}
        elif is_plain_out_of_scope(line):
            entries[number] = {"id": number, "status": "out_of_scope", "answer": None}
    return entries


def normalize_questions(raw: Any) -> list[Item]:
    """Turns the model's questions into items with ids 1..n, at most MAX_QUESTIONS."""
    if not isinstance(raw, list):
        raise ClientError("The LLM answer has no list of questions.")

    items: list[Item] = []
    for entry in raw:
        if not isinstance(entry, dict):
            continue
        question = str(entry.get("question", "")).strip()
        if not question:
            continue
        proposal = entry.get("proposal")
        source = entry.get("source")
        items.append(
            {
                "id": len(items) + 1,
                "question": question,
                "proposal": str(proposal).strip() or None if proposal else None,
                "source": str(source).strip() or None if source else None,
                "blocking": entry.get("blocking") is not False,
                "status": "pending",
            }
        )
        if len(items) == MAX_QUESTIONS:
            break
    return items


def confirm_proposals(
    items: list[Item], decisions: list[Decision], round_number: int
) -> tuple[list[Decision], list[Item]]:
    """An "ok" confirms only the proposals of the current round; questions without one stay."""
    confirmed = list(decisions)
    remaining: list[Item] = []
    for item in items:
        if item["proposal"]:
            confirmed.append(
                {"question": item["question"], "decision": item["proposal"], "round": round_number}
            )
        else:
            remaining.append(item)
    return confirmed, remaining


def exclude_all(
    items: list[Item], excluded: list[Decision], round_number: int
) -> tuple[list[Decision], list[Item]]:
    """ "Out of scope" for the whole round: every open question becomes an explicit exclusion."""
    result = list(excluded)
    for item in items:
        result.append(
            {"question": item["question"], "decision": OUT_OF_SCOPE_NOTE, "round": round_number}
        )
    return result, []


def apply_classification(
    items: list[Item],
    classified: Any,
    decisions: list[Decision],
    excluded: list[Decision],
    round_number: int,
) -> tuple[list[Decision], list[Decision], list[Item]]:
    """Applies the reading of a partial reply with strict rules.

    Only a known id counts. "confirmed" needs a proposal, "answered" needs an answer text.
    "out_of_scope" becomes an explicit exclusion, never a confirmed decision. A rejection is
    never a confirmation: the question stays open and blocking. What was not mentioned stays
    pending. Returns the decisions, the exclusions and the questions still open.
    """
    by_id: dict[int, dict[str, Any]] = {}
    if isinstance(classified, list):
        for entry in classified:
            if isinstance(entry, dict) and isinstance(entry.get("id"), int):
                by_id[entry["id"]] = entry

    confirmed = list(decisions)
    exclusions = list(excluded)
    remaining: list[Item] = []
    for item in items:
        entry = by_id.get(item["id"], {})
        status = entry.get("status") if entry.get("status") in STATUSES else "pending"
        answer = str(entry.get("answer") or "").strip()

        if status == "confirmed" and item["proposal"]:
            confirmed.append(
                {"question": item["question"], "decision": item["proposal"], "round": round_number}
            )
        elif status == "answered" and answer:
            confirmed.append(
                {"question": item["question"], "decision": answer, "round": round_number}
            )
        elif status == "out_of_scope":
            note = answer or OUT_OF_SCOPE_NOTE
            exclusions.append(
                {"question": item["question"], "decision": note, "round": round_number}
            )
        elif status == "rejected":
            remaining.append({**item, "blocking": True, "status": "rejected"})
        else:
            remaining.append(item)
    return confirmed, exclusions, remaining


def render_refinement(state: RefineState) -> str:
    """Markdown with the progress of the refinement; saved after each round."""
    decisions = state.get("decisions", [])
    exclusions = state.get("out_of_scope", [])
    items = state.get("items", [])
    lines = [
        f"# Refinement of #{state.get('card_id')}: {state.get('card_title', '')}",
        "",
        "**Status:** Needs refinement",
        f"**Round:** {state.get('round_number', 0)}",
        "",
        "## Confirmed decisions",
        "",
    ]
    lines += [f"- {d['question']} -> {d['decision']} (round {d['round']})" for d in decisions]
    if not decisions:
        lines.append("None.")

    lines += ["", "## Out of scope (chosen by the user)", ""]
    lines += [f"- {d['question']} (round {d['round']})" for d in exclusions]
    if not exclusions:
        lines.append("None.")

    lines += ["", "## Pending proposals and open questions", ""]
    for item in items:
        flag = "blocking" if item["blocking"] else "non-blocking"
        line = f"{item['id']}. [{flag}] {item['question']}"
        if item["status"] == "rejected":
            line += " (the previous proposal was rejected)"
        elif item["proposal"]:
            line += f" Proposal, pending confirmation: {item['proposal']}"
        lines.append(line)
    if not items:
        lines.append("None.")
    return "\n".join(lines) + "\n"
