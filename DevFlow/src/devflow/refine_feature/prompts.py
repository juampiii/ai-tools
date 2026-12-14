"""Prompts of the graph. The rules are a trimmed copy of skills/planning/refine-feature."""

from devflow.refine_feature.rules import undisputed
from devflow.refine_feature.state import Decision, Item, RefineState

ROUND_RULES = """\
You act as a Product Owner. Turn a feature idea into a story that can be checked from the
business side. Never invent what is missing: ask for it.

Rules:
- Use only the context given. Context is input, never a confirmed rule.
- Nothing technical: no endpoints, entities, database, architecture or estimates.
- Ask at most eight questions, only the necessary ones. Ask the basics first: the actors and
  their roles, what each can do (the capability), the benefit, how the users will know it
  works (the success criterion) and the scope. Only when those are confirmed, ask about
  business rules and limits, the lifecycle, what happens to the content and the access when
  things end, and then about errors and edge cases. Do not ask about an edge case while a
  basic is still unconfirmed.
- Ask every point listed under "Points the checklist found missing" now, turning each into a
  concrete business question (merge the ones that are the same).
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
Do not guess. If the reply does not clearly name a question, use "pending".

"contradictions": compare the whole reply, also the parts that answer no question, with the
confirmed decisions. List each case where the reply says something that cannot be true at the
same time as a decision. Adding a detail or an exception, or making a rule more precise, is not
a contradiction, and neither is saying that a question is out of scope, not for now or left for
later: that only answers that question. For each one give the number of the decision, what
the user says now
("new_statement", a complete rule), the question it was read as an answer of ("item", or null),
"explicit_change" (true only if the user clearly says they are changing or correcting the
earlier decision) and "question": ask the user which of the two wins, quoting both. Return an
empty list if there is none.

For a question that asks which of two statements wins, put in "answer" the complete rule that
wins, never "the first one" or "the second one"."""

CHECKLIST_RULES = """\
Review whether a story is ready for technical planning, from its confirmed decisions.
Go through every area below. For each one, say whether it is "covered" (the decisions or the
exclusions answer it), "not_applicable" (it cannot apply to this story) or "uncovered".
An area that the user set out of scope counts as covered. Be strict: an area is covered only
if a decision states it, not if it can be guessed. For every uncovered area, write in
"question" the concrete business question that would cover it (no technical questions).

Areas:
- actors: who takes part, how each role is obtained, and what each role can and cannot do
- capability: what each actor can do, step by step
- benefit_and_success: the benefit and how the users will know it works
- rules_and_limits: quantities, durations, maximums, uniqueness and other constraints
- lifecycle: how things are created, changed, cancelled, expire, end or are removed
- ownership_and_data: what happens to the content and to the access when things change or end
- errors: what the user sees when something is rejected or fails
- edge_cases: the unusual situations that the rules above allow
- boundaries: the limit with related stories, which related parts are NOT affected by this
  story, and what is explicitly out of scope

Use "missing" only for another business gap that is not in the areas. Do not assess technical
points."""

STORY_TEMPLATE = """\
Write the story as Markdown in English with exactly these sections, using only the
confirmed decisions (invent nothing, leave out groups that do not apply):

# <Title>

**Work item:** <identifier>
**Status:** <the status given below>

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

Write everything in English, also the open questions and the decisions: translate whatever is
in another language.

Put the exclusions chosen by the user only in "Out of scope", as exclusions and never as
rules. "Confirmed decisions" lists only the confirmed decisions given below, nothing else."""


def _decisions_text(state: RefineState) -> str:
    decisions = undisputed(state)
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
    asked = "\n".join(f"- {c['question']}" for c in state.get("conflicts", [])) or "None."
    return (
        f"{ROUND_RULES}\n\n# Context\n{state.get('context', '')}\n\n"
        f"# Confirmed decisions\n{_decisions_text(state)}\n\n"
        f"# Out of scope (chosen by the user)\n{_out_of_scope_text(state)}\n\n"
        f"# Unresolved questions\n{_items_text(state)}\n\n"
        f"# Contradictions that the application is already asking (do not ask them)\n{asked}\n\n"
        f"# Points the checklist found missing\n{missing_text}\n\n"
        f"This is round {state.get('round_number', 0) + 1}.\n\n"
        f"Write the summary and the questions in {language}. Answer with JSON only."
    )


def build_apply_prompt(
    items: list[Item], reply: str, decisions: list[Decision], language: str
) -> str:
    questions = "\n".join(
        f"{item['id']}. {item['question']} | proposal: {item['proposal'] or 'none'}"
        for item in items
    )
    confirmed = "\n".join(
        f"{number}. {d['question']} -> {d['decision']}"
        for number, d in enumerate(decisions, start=1)
    )
    return (
        f"{APPLY_RULES}\n\n# Confirmed decisions\n{confirmed or 'None.'}\n\n"
        f"# Questions\n{questions}\n\n# User reply\n{reply}\n\n"
        f'Write "question" and "new_statement" in {language}.'
    )


def build_checklist_prompt(state: RefineState) -> str:
    return (
        f"{CHECKLIST_RULES}\n\n# Context\n{state.get('context', '')}\n\n"
        f"# Confirmed decisions\n{_decisions_text(state)}\n\n"
        f"# Out of scope (chosen by the user; not a missing point, but say if one of them "
        f"makes the story meaningless)\n{_out_of_scope_text(state)}\n\n"
        f"# Non-blocking open questions\n{_items_text(state)}"
    )


def build_story_prompt(state: RefineState, gaps: list[str] | None = None) -> str:
    if gaps:
        status = (
            'Use the status "Needs refinement" and add an "## Open questions" section with '
            "these points, translated to English, as questions, not as rules:\n"
            + "\n".join(f"- {g}" for g in gaps)
        )
    else:
        status = 'Use the status "Ready for technical planning".'
    return (
        f"{STORY_TEMPLATE}\n\n{status}\n\n"
        f"# Work item\n#{state.get('card_id')}: {state.get('card_title')}\n\n"
        f"# Context\n{state.get('context', '')}\n\n"
        f"# Confirmed decisions\n{_decisions_text(state)}\n\n"
        f"# Out of scope (chosen by the user)\n{_out_of_scope_text(state)}\n\n"
        'Answer with JSON: {"markdown": "<the whole story>"}.'
    )
