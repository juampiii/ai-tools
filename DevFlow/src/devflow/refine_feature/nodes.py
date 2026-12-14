from collections.abc import Callable
from typing import Any

from langgraph.types import interrupt

from devflow.refine_feature.prompts import (
    build_apply_prompt,
    build_checklist_prompt,
    build_round_prompt,
    build_story_prompt,
)
from devflow.refine_feature.rules import (
    MAX_QUESTIONS,
    apply_classification,
    classify_trivial,
    confirm_proposals,
    conflict_items,
    drop_repeated,
    exclude_all,
    format_context,
    has_free_text,
    is_plain_ok,
    is_plain_out_of_scope,
    is_valid_story,
    normalize_questions,
    out_of_scope_ids,
    parse_json,
    parse_numbered,
    read_contradictions,
    render_refinement,
    uncovered_questions,
)
from devflow.refine_feature.state import RefineState
from devflow.shared.errors import ClientError
from devflow.shared.llm_client import LlmClient, LlmResponse
from devflow.shared.story_store import StoryStore
from devflow.shared.tracker import CardDetails, TrackerClient

Node = Callable[[RefineState], dict[str, Any]]

STORY_FILENAME = "story.en.md"
PROGRESS_FILENAME = "refinement.md"

_OPTIONAL_TEXT = {"type": ["string", "null"]}
ROUND_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "questions": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "question": {"type": "string"},
                    "proposal": _OPTIONAL_TEXT,
                    "source": _OPTIONAL_TEXT,
                    "blocking": {"type": "boolean"},
                },
                "required": ["question", "proposal", "source", "blocking"],
            },
        },
    },
    "required": ["summary", "questions"],
}
APPLY_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "items": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "status": {
                        "type": "string",
                        "enum": ["confirmed", "answered", "rejected", "out_of_scope", "pending"],
                    },
                    "answer": _OPTIONAL_TEXT,
                },
                "required": ["id", "status", "answer"],
            },
        },
        "contradictions": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "decision": {"type": "integer"},
                    "item": {"type": ["integer", "null"]},
                    "new_statement": {"type": "string"},
                    "explicit_change": {"type": "boolean"},
                    "question": {"type": "string"},
                },
                "required": ["decision", "item", "new_statement", "explicit_change", "question"],
            },
        },
    },
    "required": ["items", "contradictions"],
}
STORY_ATTEMPTS = 2

CHECKLIST_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "areas": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "area": {"type": "string"},
                    "status": {
                        "type": "string",
                        "enum": ["covered", "not_applicable", "uncovered"],
                    },
                    "question": _OPTIONAL_TEXT,
                },
                "required": ["area", "status", "question"],
            },
        },
        "ready": {"type": "boolean"},
        "missing": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["areas", "ready", "missing"],
}
STORY_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {"markdown": {"type": "string"}},
    "required": ["markdown"],
}


def usage_entry(node: str, response: LlmResponse) -> dict[str, Any]:
    return {
        "node": node,
        "model": response.model,
        "input_tokens": response.input_tokens,
        "output_tokens": response.output_tokens,
        "cost": response.cost,
    }


def make_read_context(tracker: TrackerClient, store: StoryStore) -> Node:
    def read_context(state: RefineState) -> dict[str, Any]:
        # A run starts from scratch, so it must not replace the work of an earlier one.
        if not state.get("overwrite") and any(
            store.exists(state["card_id"], name) for name in (PROGRESS_FILENAME, STORY_FILENAME)
        ):
            return {
                "error": f"Work item {state['card_id']} already has a saved refinement. "
                "Use --overwrite to start again from scratch."
            }
        try:
            card = tracker.get_card(state["card_id"])
        except ClientError as exc:
            return {"error": str(exc)}
        # The context helps but is not required: without it the questions are only poorer.
        try:
            details = tracker.get_card_details(state["card_id"])
        except ClientError as exc:
            details = CardDetails(warnings=(f"The context could not be read: {exc}",))

        return {
            "card_title": card.title,
            "context": format_context(card, details, state.get("extra_context", "")),
            "warnings": list(details.warnings),
        }

    return read_context


def make_round(llm: LlmClient, language: str) -> Node:
    def round_(state: RefineState) -> dict[str, Any]:
        try:
            response = llm.complete(build_round_prompt(state, language), "Medium", ROUND_SCHEMA)
            data = parse_json(response.response)
            items = drop_repeated(
                normalize_questions(data.get("questions")),
                state.get("decisions", []),
                state.get("out_of_scope", []),
            )
            # The open contradictions go first and are written by the application.
            asked = conflict_items(state.get("conflicts", []))
            items = asked + [
                {**item, "id": len(asked) + number}
                for number, item in enumerate(items[: MAX_QUESTIONS - len(asked)], start=1)
            ]
        except ClientError as exc:
            return {"error": str(exc)}

        result: dict[str, Any] = {
            "round_number": state.get("round_number", 0) + 1,
            "summary": str(data.get("summary", "")).strip(),
            "items": items,
            "usage": [usage_entry("round", response)],
        }
        if not items:
            # Nothing new to ask while the checklist still misses points: the graph stops.
            result["outcome"] = "stalled"
        return result

    return round_


def make_save_progress(store: StoryStore) -> Node:
    def save_progress(state: RefineState) -> dict[str, Any]:
        try:
            path = store.save(state["card_id"], PROGRESS_FILENAME, render_refinement(state))
        except ClientError as exc:
            return {"error": str(exc)}
        return {"saved_path": str(path)}

    return save_progress


def human_reply(state: RefineState) -> dict[str, Any]:
    """Pauses the graph until the user answers. It has no side effects before the interrupt."""
    reply = interrupt(
        {
            "kind": "reply",
            "round": state["round_number"],
            "warnings": state.get("warnings", []),
            "summary": state.get("summary", ""),
            "items": state.get("items", []),
        }
    )
    return {"reply": reply}


def make_apply(llm: LlmClient, store: StoryStore, language: str = "Spanish") -> Node:
    def apply(state: RefineState) -> dict[str, Any]:
        update = interpret(state)
        if "items" not in update:
            return update
        # The answers are written at once: the graph may end before the next round.
        try:
            path = store.save(
                state["card_id"], PROGRESS_FILENAME, render_refinement({**state, **update})
            )
        except ClientError as exc:
            return {**update, "error": str(exc)}
        return {**update, "saved_path": str(path)}

    def interpret(state: RefineState) -> dict[str, Any]:
        reply = state.get("reply") or {}
        if reply.get("action") == "stop":
            return {"outcome": "stopped"}

        text = str(reply.get("text", "")).strip()
        items = state.get("items", [])
        decisions = state.get("decisions", [])
        excluded = state.get("out_of_scope", [])
        round_number = state.get("round_number", 0)
        if not text:
            return {}

        # With no proposal to confirm, a "yes" is an answer that the model has to read.
        if is_plain_ok(text) and any(item["proposal"] for item in items):
            confirmed, remaining = confirm_proposals(items, decisions, round_number)
            return {"decisions": confirmed, "items": remaining}
        if is_plain_out_of_scope(text):
            exclusions, remaining = exclude_all(items, excluded, round_number)
            return {"out_of_scope": exclusions, "items": remaining}

        # Numbered lines that are only "ok" or "out of scope" are read in code; the model is
        # asked only about what is left, and not at all when nothing is left.
        entries = classify_trivial(items, text)
        numbered = parse_numbered(text)
        known = {item["id"] for item in items}
        if has_free_text(items, text):
            # Text outside the numbered lines may answer or qualify any question.
            entries, to_ask, need_model = {}, items, True
        elif numbered:
            to_ask = [
                item for item in items if item["id"] in numbered and item["id"] not in entries
            ]
            need_model = bool(to_ask) or not (set(numbered) & known)
            to_ask = to_ask or items
        else:
            to_ask, need_model = items, True

        usage: list[dict[str, Any]] = []
        classified = list(entries.values())
        raw_contradictions: object = []
        if need_model:
            try:
                # Comparing with earlier decisions needs more than the cheapest model.
                response = llm.complete(
                    build_apply_prompt(to_ask, text, decisions, language),
                    "Medium" if decisions else "Low",
                    APPLY_SCHEMA,
                )
                data = parse_json(response.response)
            except ClientError as exc:
                return {"error": str(exc)}
            model_entries = data.get("items")
            raw_contradictions = data.get("contradictions")
            if isinstance(model_entries, list):
                classified += [
                    e for e in model_entries if not (isinstance(e, dict) and e.get("id") in entries)
                ]
            usage.append(usage_entry("apply", response))

        new_conflicts, changes, disputed = read_contradictions(
            raw_contradictions, decisions, ignored_items=out_of_scope_ids(classified)
        )
        # An answer that contradicts an earlier one is not confirmed until the user chooses.
        classified = [
            e for e in classified if not (isinstance(e, dict) and e.get("id") in disputed)
        ]
        asked = [item for item in items if "conflict" in item]
        confirmed, exclusions, remaining = apply_classification(
            [item for item in items if "conflict" not in item],
            classified,
            decisions,
            excluded,
            round_number,
        )
        answers = {
            e["id"]: str(e.get("answer") or "").strip()
            for e in classified
            if isinstance(e, dict)
            and isinstance(e.get("id"), int)
            and e.get("status") == "answered"
        }
        settled: set[int] = set(changes)
        for item in asked:
            if answer := answers.get(item["id"]):
                changes[item["conflict"]] = answer
                settled.add(item["conflict"])
            else:
                remaining.append(item)
        for index, decision in changes.items():
            confirmed[index] = {**confirmed[index], "decision": decision, "round": round_number}
        conflicts = {
            c["decision"]: c for c in state.get("conflicts", []) if c["decision"] not in settled
        }
        conflicts.update({c["decision"]: c for c in new_conflicts})

        result: dict[str, Any] = {
            "decisions": confirmed,
            "out_of_scope": exclusions,
            "items": remaining,
            "conflicts": list(conflicts.values()),
        }
        if usage:
            result["usage"] = usage
        return result

    return apply


def make_checklist(llm: LlmClient) -> Node:
    def checklist(state: RefineState) -> dict[str, Any]:
        if conflicts := state.get("conflicts"):
            return {"ready": False, "missing": [c["question"] for c in conflicts]}
        blocking = [item["question"] for item in state.get("items", []) if item["blocking"]]
        if blocking:
            return {"ready": False, "missing": blocking}
        if not state.get("decisions"):
            return {"ready": False, "missing": ["No business decision is confirmed yet."]}

        try:
            response = llm.complete(build_checklist_prompt(state), "Medium", CHECKLIST_SCHEMA)
            data = parse_json(response.response)
        except ClientError as exc:
            return {"error": str(exc)}

        missing = uncovered_questions(data.get("areas"))
        raw_missing = data.get("missing")
        if isinstance(raw_missing, list):
            missing += [str(m).strip() for m in raw_missing if str(m).strip()]
        # The model proposes; the rule decides: no "ready" while an area is uncovered.
        ready = data.get("ready") is True and not missing
        if not ready and not missing:
            missing = ["The review did not approve the story and gave no reason."]
        return {"ready": ready, "missing": missing, "usage": [usage_entry("checklist", response)]}

    return checklist


def confirm_close(state: RefineState) -> dict[str, Any]:
    """The user decides when the story is closed. No side effects before the interrupt."""
    value = interrupt(
        {
            "kind": "close",
            "decisions": state.get("decisions", []),
            "out_of_scope": state.get("out_of_scope", []),
            "items": state.get("items", []),
            "gaps": _gaps(state),
        }
    )
    action = value.get("action") if isinstance(value, dict) else None
    return {"close_action": "close" if action == "close" else "continue"}


def _gaps(state: RefineState) -> list[str]:
    """The points still missing when the story is closed before the checklist is satisfied."""
    return [] if state.get("ready") else list(state.get("missing", []))


def make_compose(llm: LlmClient, store: StoryStore) -> Node:
    def compose(state: RefineState) -> dict[str, Any]:
        gaps = _gaps(state)
        usage: list[dict[str, Any]] = []
        try:
            markdown = ""
            for _attempt in range(STORY_ATTEMPTS):
                response = llm.complete(build_story_prompt(state, gaps), "Medium", STORY_SCHEMA)
                usage.append(usage_entry("compose", response))
                markdown = str(parse_json(response.response).get("markdown", "")).strip()
                if is_valid_story(markdown):
                    break
            else:
                raise ClientError("The LLM did not return a valid story.")
            path = store.save(state["card_id"], STORY_FILENAME, markdown + "\n")
            store.save(
                state["card_id"], PROGRESS_FILENAME, render_refinement(state, ready=not gaps)
            )
        except ClientError as exc:
            return {"error": str(exc)}

        return {
            "story_path": str(path),
            "outcome": "closed_with_gaps" if gaps else "ready",
            "usage": usage,
        }

    return compose
