"""Rules of the refinement that must not depend on the model: plain functions over the state."""

import json
import re
from difflib import SequenceMatcher
from typing import Any

from devflow.refine_feature.state import Decision, Item, RefineState
from devflow.shared.errors import ClientError

MAX_QUESTIONS = 8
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
SIMILAR_QUESTION_RATIO = 0.8
_DISCLAIMER = re.compile(
    r"(es solo una propuesta|solo es una propuesta|pendiente de confirm|hay que confirmar|"
    r"por confirmar|a confirmar|pending confirmation|to be confirmed|must be confirmed|"
    r"is only a proposal|just a proposal)",
    re.IGNORECASE,
)
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")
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


def has_free_text(items: list[Item], text: str) -> bool:
    """True when a numbered reply also has lines that do not belong to any open question."""
    known = {item["id"] for item in items}
    lines = [line for line in text.splitlines() if line.strip()]
    matched = [_NUMBERED_LINE.match(line) for line in lines]
    numbered = [bool(m) and int(m.group(1)) in known for m in matched]
    return any(numbered) and not all(numbered)


def classify_trivial(items: list[Item], text: str) -> dict[int, dict[str, Any]]:
    """Reads in code the numbered lines that are only an "ok" or only "out of scope"."""
    proposals = {item["id"]: item["proposal"] for item in items}
    entries: dict[int, dict[str, Any]] = {}
    for number, line in parse_numbered(text).items():
        if number not in proposals:
            continue
        if is_plain_ok(line) and proposals[number]:
            entries[number] = {"id": number, "status": "confirmed", "answer": None}
        elif is_plain_out_of_scope(line):
            entries[number] = {"id": number, "status": "out_of_scope", "answer": None}
    return entries


def clean_proposal(text: str) -> str | None:
    """Removes the "pending confirmation" disclaimers the model writes inside a proposal.

    The disclaimer is the app's job (the proposal is shown as pending), and it must not end up
    in a confirmed decision. Parentheses and sentences that carry it are dropped.
    """
    without_parentheses = re.sub(
        r"\s*[(\[][^)\]]*" + _DISCLAIMER.pattern + r"[^)\]]*[)\]]",
        "",
        text,
        flags=re.IGNORECASE,
    )
    sentences = _SENTENCE_END.split(without_parentheses.strip())
    kept = [s for s in sentences if not _DISCLAIMER.search(s)]
    return " ".join(kept).strip() or None


def _same_question(first: str, second: str) -> bool:
    a = " ".join(re.sub(r"[^\w ]+", " ", first.lower()).split())
    b = " ".join(re.sub(r"[^\w ]+", " ", second.lower()).split())
    return bool(a and b) and SequenceMatcher(None, a, b).ratio() >= SIMILAR_QUESTION_RATIO


def drop_repeated(
    items: list[Item], decisions: list[Decision], excluded: list[Decision]
) -> list[Item]:
    """Removes the questions that repeat one that is already confirmed or set out of scope.

    A question counts as repeated when its text is very similar (or equal) to a decided one
    or to an earlier question of the same round. The ids are renumbered from 1.

    This is only a net for near-duplicates: a paraphrase with different words is not caught.
    The main protection is that confirmed decisions reach the next round as clean text.
    """
    known = [d["question"] for d in decisions] + [d["question"] for d in excluded]
    kept: list[Item] = []
    for item in items:
        if any(_same_question(item["question"], other) for other in known):
            continue
        if any(_same_question(item["question"], other["question"]) for other in kept):
            continue
        kept.append({**item, "id": len(kept) + 1})
    return kept


def is_valid_story(markdown: str) -> bool:
    """A story has at least a title and one section; anything else is a degenerate answer."""
    lines = [line for line in markdown.splitlines() if line.strip()]
    return (
        len(lines) >= 5
        and lines[0].startswith("#")
        and any(line.startswith("## ") for line in lines)
    )


def round_added_nothing(state: RefineState) -> bool:
    """True when the last round confirmed no decision and left nothing blocking.

    It needs at least one earlier decision, so there is something to close with.
    """
    decisions = state.get("decisions", [])
    if not decisions or any(item["blocking"] for item in state.get("items", [])):
        return False
    current = state.get("round_number", 0)
    return all(decision["round"] != current for decision in decisions)


def uncovered_questions(areas: Any) -> list[str]:
    """The questions of the areas that the checklist reviewed and found uncovered."""
    questions: list[str] = []
    if not isinstance(areas, list):
        return questions
    for entry in areas:
        if not isinstance(entry, dict) or entry.get("status") != "uncovered":
            continue
        question = str(entry.get("question") or "").strip()
        questions.append(question or f"The area '{entry.get('area', 'unknown')}' is not covered.")
    return questions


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
                "proposal": clean_proposal(str(proposal)) if proposal else None,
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


def render_refinement(state: RefineState, ready: bool = False) -> str:
    """Markdown with the progress of the refinement; saved after each round and when closing."""
    decisions = state.get("decisions", [])
    exclusions = state.get("out_of_scope", [])
    items = state.get("items", [])
    lines = [
        f"# Refinement of #{state.get('card_id')}: {state.get('card_title', '')}",
        "",
        f"**Status:** {'Ready for technical planning' if ready else 'Needs refinement'}",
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
