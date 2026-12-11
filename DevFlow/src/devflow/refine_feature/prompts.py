"""Prompts of the graph. The rules are a trimmed copy of skills/planning/refine-feature."""

from devflow.refine_feature.state import Item, RefineState

ROUND_RULES = """\
You act as a Product Owner. Turn a feature idea into a story that can be checked from the
business side. Never invent what is missing: ask for it.

Rules:
- Use only the context given. Context is input, never a confirmed rule.
- Nothing technical: no endpoints, entities, database, architecture or estimates.
- Ask at most five questions, only the necessary ones. Ask the basics first: who benefits
  (the role), what they can do (the capability), the benefit and the scope. Only when those
  are confirmed, ask about business rules, and then about errors and edge cases. Do not ask
  about an edge case while a basic is still unconfirmed.
- Write each proposal as a plain statement of the rule. Never add notes such as "pending
  confirmation" or "this is only a proposal": the application already shows it as pending.
- Do not repeat a confirmed decision or a question the user set out of scope. Ask again,
  with a new proposal or none, the unresolved questions that the user rejected.
- Add a proposal to a question only when the context gives a basis, and name the source.
  If there is no basis, set the proposal to null. Never present a proposal as a rule.
- Mark a question as blocking if its answer could change who can do what, the benefit,
  the scope, the rules or the acceptable result.
- If nothing business-related is left to ask, return an empty list of questions."""

APPLY_RULES = """\
Read the user's reply to the questions of a refinement round and classify each question.
Statuses:
- "confirmed": the user accepts the proposal of that question as it is.
- "answered": the user gives their own answer; put it in "answer".
- "rejected": the user refuses the proposal and gives no answer.
- "out_of_scope": the user says the question is out of scope, not for now or left for later.
  Never use "answered" for that.
- "pending": the reply says nothing about it, or the user is not sure.
Do not guess. If the reply does not clearly name a question, use "pending"."""

CHECKLIST_RULES = """\
Decide whether a story is ready for technical planning, from its confirmed decisions.
It is ready only if: the role that benefits, the capability and the business value are
clear; the business rules are defined; there are criteria for the happy path, the errors
and the edge cases that apply; what is out of scope is explicit. List in "missing" every
business point that is not covered. Do not assess technical points."""

STORY_TEMPLATE = """\
Write the story as Markdown in English with exactly these sections, using only the
confirmed decisions (invent nothing, leave out groups that do not apply):

# <Title>

**Work item:** <identifier>
**Status:** Ready for technical planning

## User story
As a <role>, I want <capability>, so that <benefit>.

## Context and problem
## Business rules
## Acceptance criteria
### Happy path
- Given <situation>, when <action>, then <observable result>.
### Errors
### Edge cases
## Out of scope
## Confirmed decisions

Put the exclusions chosen by the user only in "Out of scope", as exclusions and never as
rules. "Confirmed decisions" lists only the confirmed decisions given below, nothing else."""


def _decisions_text(state: RefineState) -> str:
    decisions = state.get("decisions", [])
    if not decisions:
        return "None."
    return "\n".join(f"- {d['question']} -> {d['decision']}" for d in decisions)


def _out_of_scope_text(state: RefineState) -> str:
    excluded = state.get("out_of_scope", [])
    if not excluded:
        return "None."
    return "\n".join(f"- {d['question']}" for d in excluded)


def _items_text(state: RefineState) -> str:
    items = state.get("items", [])
    if not items:
        return "None."
    lines = []
    for item in items:
        note = " (the user rejected the previous proposal)" if item["status"] == "rejected" else ""
        lines.append(f"- {item['question']}{note}")
    return "\n".join(lines)


def build_round_prompt(state: RefineState, language: str) -> str:
    missing = state.get("missing") or []
    missing_text = "\n".join(f"- {m}" for m in missing) or "None."
    return (
        f"{ROUND_RULES}\n\n# Context\n{state.get('context', '')}\n\n"
        f"# Confirmed decisions\n{_decisions_text(state)}\n\n"
        f"# Out of scope (chosen by the user)\n{_out_of_scope_text(state)}\n\n"
        f"# Unresolved questions\n{_items_text(state)}\n\n"
        f"# Points the checklist found missing\n{missing_text}\n\n"
        f"This is round {state.get('round_number', 0) + 1}.\n\n"
        f"Write the summary and the questions in {language}. Answer with JSON only."
    )


def build_apply_prompt(items: list[Item], reply: str) -> str:
    questions = "\n".join(
        f"{item['id']}. {item['question']} | proposal: {item['proposal'] or 'none'}"
        for item in items
    )
    return f"{APPLY_RULES}\n\n# Questions\n{questions}\n\n# User reply\n{reply}"


def build_checklist_prompt(state: RefineState) -> str:
    return (
        f"{CHECKLIST_RULES}\n\n# Context\n{state.get('context', '')}\n\n"
        f"# Confirmed decisions\n{_decisions_text(state)}\n\n"
        f"# Out of scope (chosen by the user; not a missing point, but say if one of them "
        f"makes the story meaningless)\n{_out_of_scope_text(state)}\n\n"
        f"# Non-blocking open questions\n{_items_text(state)}"
    )


def build_story_prompt(state: RefineState) -> str:
    return (
        f"{STORY_TEMPLATE}\n\n# Work item\n#{state.get('card_id')}: {state.get('card_title')}\n\n"
        f"# Context\n{state.get('context', '')}\n\n"
        f"# Confirmed decisions\n{_decisions_text(state)}\n\n"
        f"# Out of scope (chosen by the user)\n{_out_of_scope_text(state)}\n\n"
        'Answer with JSON: {"markdown": "<the whole story>"}.'
    )
