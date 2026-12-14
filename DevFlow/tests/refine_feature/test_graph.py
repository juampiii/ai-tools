import json

import pytest
from langgraph.types import Command

from tests.refine_feature.conftest import (
    VALID_STORY,
    apply_json,
    checklist_json,
    question,
    round_json,
    story_json,
)


def interrupt_payload(result: dict) -> dict:
    return result["__interrupt__"][0].value


def start(graph, config, extra: str = "") -> dict:
    return graph.invoke({"card_id": 39, "extra_context": extra}, config)


def test_first_round_saves_progress_and_waits_for_the_reply(make_graph, store, config):
    graph, llm = make_graph([round_json(question("Who?", "Both"))])

    result = start(graph, config)

    payload = interrupt_payload(result)
    assert payload["kind"] == "reply"
    assert payload["round"] == 1
    assert (39, "refinement.md") in store.files
    assert (39, "story.en.md") not in store.files
    assert len(llm.calls) == 1


def test_ok_confirms_the_proposals_without_calling_the_llm_to_read_the_reply(make_graph, config):
    graph, llm = make_graph(
        [round_json(question("Who?", "Both")), checklist_json(True), story_json()]
    )
    start(graph, config)

    result = graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    assert interrupt_payload(result)["kind"] == "close"
    assert [call[1] for call in llm.calls] == ["Medium", "Medium"]


def test_closing_writes_the_story_after_the_user_confirms(make_graph, store, config):
    graph, _ = make_graph(
        [round_json(question("Who?", "Both")), checklist_json(True), story_json()]
    )
    start(graph, config)
    graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    assert (39, "story.en.md") not in store.files

    result = graph.invoke(Command(resume={"action": "close"}), config)

    assert result["outcome"] == "ready"
    assert store.files[(39, "story.en.md")] == VALID_STORY


def test_a_blocking_question_without_proposal_sends_the_graph_to_another_round(make_graph, config):
    graph, llm = make_graph(
        [
            round_json(question("Who?", "Both"), question("Which menu?")),
            round_json(question("Which menu?", "The whole week")),
        ]
    )
    start(graph, config)

    result = graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    payload = interrupt_payload(result)
    assert payload["kind"] == "reply"
    assert payload["round"] == 2
    assert len(llm.calls) == 2
    assert "Who? -> Both" in llm.calls[1][0]


def test_a_partial_reply_is_read_with_the_cheap_complexity(make_graph, config):
    graph, llm = make_graph(
        [
            round_json(question("Q one", "A"), question("Q two", "B")),
            apply_json(
                {"id": 1, "status": "confirmed", "answer": None},
                {"id": 2, "status": "rejected", "answer": None},
            ),
            round_json(question("Q two")),
        ]
    )
    start(graph, config)

    result = graph.invoke(Command(resume={"action": "reply", "text": "la 1 vale, la 2 no"}), config)

    assert llm.calls[1][1] == "Low"
    assert "Q one -> A" in llm.calls[2][0]
    assert "the user rejected the previous proposal" in llm.calls[2][0]
    assert interrupt_payload(result)["round"] == 2


def test_stopping_ends_without_writing_the_story(make_graph, store, config):
    graph, llm = make_graph([round_json(question("Who?", "Both"))])
    start(graph, config)

    result = graph.invoke(Command(resume={"action": "stop"}), config)

    assert result["outcome"] == "stopped"
    assert (39, "story.en.md") not in store.files
    assert len(llm.calls) == 1


def test_declining_to_close_goes_back_to_another_round(make_graph, store, config):
    graph, _ = make_graph(
        [
            round_json(question("Who?", "Both")),
            checklist_json(True),
            round_json(question("Anything else?", "No", blocking=False)),
        ]
    )
    start(graph, config)
    graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    result = graph.invoke(Command(resume={"action": "continue"}), config)

    assert interrupt_payload(result)["round"] == 2
    assert (39, "story.en.md") not in store.files


def test_a_tracker_failure_ends_with_an_error_and_never_calls_the_llm(make_graph, tracker, config):
    tracker.card = None
    tracker.error = "Work item not found"
    graph, llm = make_graph([round_json()])

    result = start(graph, config)

    assert result["error"] == "Work item not found"
    assert llm.calls == []


def test_an_llm_failure_ends_with_an_error_and_writes_nothing(make_graph, store, config):
    graph, _ = make_graph([round_json()], llm_error="The LLM CLI failed (502)")

    result = start(graph, config)

    assert "502" in result["error"]
    assert store.files == {}


def test_out_of_scope_replies_are_read_in_code_and_shown_when_closing(make_graph, store, config):
    graph, llm = make_graph(
        [
            round_json(question("Who?", "Both"), question("Pantry?"), question("Prices?")),
            checklist_json(True),
            story_json(),
        ]
    )
    start(graph, config)

    result = graph.invoke(
        Command(
            resume={
                "action": "reply",
                "text": "1. ok\n2. Fuera de alcance por ahora.\n3. Fuera de alcance por ahora.",
            }
        ),
        config,
    )

    payload = interrupt_payload(result)
    assert payload["kind"] == "close"
    assert [d["question"] for d in payload["decisions"]] == ["Who?"]
    assert [d["question"] for d in payload["out_of_scope"]] == ["Pantry?", "Prices?"]
    assert [call[1] for call in llm.calls] == ["Medium", "Medium"]  # no call to read the reply


def test_the_story_prompt_receives_the_exclusions_apart_from_the_decisions(make_graph, config):
    graph, llm = make_graph(
        [
            round_json(question("Who?", "Both"), question("Pantry?")),
            checklist_json(True),
            story_json(),
        ]
    )
    start(graph, config)
    graph.invoke(
        Command(resume={"action": "reply", "text": "1. ok\n2. Fuera de alcance por ahora."}), config
    )

    graph.invoke(Command(resume={"action": "close"}), config)

    story_prompt = llm.calls[-1][0]
    assert "# Out of scope (chosen by the user)\n- Pantry?" in story_prompt
    assert "Pantry? ->" not in story_prompt
    assert '"Confirmed decisions" lists only the confirmed decisions' in story_prompt


def test_a_numbered_reply_with_free_text_asks_the_model_only_about_those_lines(make_graph, config):
    graph, llm = make_graph(
        [
            round_json(question("Q one", "A"), question("Q two"), question("Q three")),
            apply_json({"id": 2, "status": "answered", "answer": "Both can"}),
            checklist_json(True),
        ]
    )
    start(graph, config)

    graph.invoke(
        Command(
            resume={
                "action": "reply",
                "text": "1. ok\n2. los dos pueden\n3. Fuera de alcance por ahora.",
            }
        ),
        config,
    )

    apply_prompt = llm.calls[1][0]
    assert "2. Q two" in apply_prompt
    assert "Q one" not in apply_prompt
    assert "Q three" not in apply_prompt


def test_a_round_with_nothing_new_to_ask_offers_to_close_with_the_gaps(make_graph, store, config):
    graph, llm = make_graph(
        [
            round_json(question("Who can generate the list?", "Both"), question("Menu part?")),
            round_json(question("Who can generate the list?")),
            story_json(),
        ]
    )
    start(graph, config)

    result = graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    payload = interrupt_payload(result)
    assert payload["kind"] == "close"
    assert payload["gaps"] == ["Menu part?"]

    final = graph.invoke(Command(resume={"action": "close"}), config)

    assert final["outcome"] == "closed_with_gaps"
    assert "Needs refinement" in llm.calls[-1][0]
    assert "- Menu part?" in llm.calls[-1][0]
    assert "**Status:** Needs refinement" in store.files[(39, "refinement.md")]


def test_declining_to_close_a_stalled_refinement_ends_without_a_story(make_graph, store, config):
    graph, _ = make_graph(
        [
            round_json(question("Who can generate the list?", "Both"), question("Menu part?")),
            round_json(question("Who can generate the list?")),
        ]
    )
    start(graph, config)
    graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    result = graph.invoke(Command(resume={"action": "continue"}), config)

    assert "__interrupt__" not in result
    assert (39, "story.en.md") not in store.files


def test_closing_saves_the_progress_as_ready(make_graph, store, config):
    graph, _ = make_graph(
        [round_json(question("Who?", "Both")), checklist_json(True), story_json()]
    )
    start(graph, config)
    graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    graph.invoke(Command(resume={"action": "close"}), config)

    assert "**Status:** Ready for technical planning" in store.files[(39, "refinement.md")]


def test_the_first_round_prompt_asks_for_the_basics_before_the_edge_cases(make_graph, config):
    graph, llm = make_graph([round_json(question("Who?", "Both"))])

    start(graph, config)

    prompt = llm.calls[0][0]
    assert "Ask the basics first" in prompt
    assert "This is round 1." in prompt
    assert 'Never add notes such as "pending' in prompt


def test_a_degenerate_story_is_asked_again_once(make_graph, store, config):
    graph, llm = make_graph(
        [
            round_json(question("Who?", "Both")),
            checklist_json(True),
            story_json("placeholder"),
            story_json(),
        ]
    )
    start(graph, config)
    graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    result = graph.invoke(Command(resume={"action": "close"}), config)

    assert result["outcome"] == "ready"
    assert store.files[(39, "story.en.md")] == VALID_STORY
    assert [u["node"] for u in result["usage"]].count("compose") == 2


def test_two_degenerate_stories_end_with_an_error_and_no_file(make_graph, store, config):
    graph, _ = make_graph(
        [
            round_json(question("Who?", "Both")),
            checklist_json(True),
            story_json("placeholder"),
            story_json("placeholder"),
        ]
    )
    start(graph, config)
    graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    result = graph.invoke(Command(resume={"action": "close"}), config)

    assert "valid story" in result["error"]
    assert (39, "story.en.md") not in store.files


def test_after_the_maximum_rounds_the_user_can_close_with_the_gaps(make_graph, store, config):
    from devflow.refine_feature.routing import MAX_ROUNDS

    responses = [round_json(question("Q0?", "p"))]
    for number in range(1, MAX_ROUNDS):
        responses += [
            checklist_json(False, uncovered=[f"Gap {number}?"]),
            round_json(question(f"Q{number}?", "p")),
        ]
    responses += [checklist_json(False, uncovered=["Last gap?"]), story_json()]
    graph, llm = make_graph(responses)
    result = start(graph, config)
    for _ in range(MAX_ROUNDS):
        result = graph.invoke(Command(resume={"action": "reply", "text": "1. ok"}), config)

    payload = interrupt_payload(result)
    assert payload["kind"] == "close"
    assert payload["gaps"] == ["Last gap?"]

    final = graph.invoke(Command(resume={"action": "close"}), config)

    assert final["outcome"] == "closed_with_gaps"
    assert "- Last gap?" in llm.calls[-1][0]


def test_the_answers_are_on_disk_when_the_user_declines_to_close(make_graph, store, config):
    graph, _ = make_graph(
        [
            round_json(question("Who?", "Both"), question("Menu part?")),
            round_json(question("Who?")),
        ]
    )
    start(graph, config)
    graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    graph.invoke(Command(resume={"action": "continue"}), config)

    assert "Who? -> Both" in store.files[(39, "refinement.md")]


def test_an_existing_refinement_is_not_overwritten(make_graph, store, config):
    graph, llm = make_graph([])
    store.files[(39, "refinement.md")] = "earlier work"

    result = start(graph, config)

    assert "--overwrite" in result["error"]
    assert store.files[(39, "refinement.md")] == "earlier work"
    assert llm.calls == []


def test_overwrite_starts_again_over_an_existing_story(make_graph, store, config):
    graph, _ = make_graph([round_json(question("Who?", "Both"))])
    store.files[(39, "story.en.md")] = "earlier story"

    result = graph.invoke({"card_id": 39, "overwrite": True}, config)

    assert interrupt_payload(result)["kind"] == "reply"


@pytest.mark.parametrize(
    "reply",
    ["1. ok\n2. ok\n3: ten at most", "1. ok\n2. ok\nthe third one: ten at most"],
)
def test_text_outside_the_numbered_lines_reaches_the_model(make_graph, config, reply):
    graph, llm = make_graph(
        [
            round_json(question("A?", "a"), question("B?", "b"), question("How many?")),
            apply_json({"id": 3, "status": "answered", "answer": "Ten at most"}),
            checklist_json(True),
        ]
    )
    start(graph, config)

    graph.invoke(Command(resume={"action": "reply", "text": reply}), config)

    assert "ten at most" in llm.calls[1][0]


def test_a_yes_to_a_question_without_a_proposal_reaches_the_model(make_graph, config):
    graph, llm = make_graph(
        [
            round_json(question("Can guests see it?")),
            apply_json({"id": 1, "status": "answered", "answer": "Guests can see it"}),
            checklist_json(True),
        ]
    )
    start(graph, config)

    result = graph.invoke(Command(resume={"action": "reply", "text": "1. ok"}), config)

    assert interrupt_payload(result)["decisions"][0]["decision"] == "Guests can see it"


def test_not_ready_without_a_reason_never_closes_as_ready(make_graph, config):
    graph, _ = make_graph(
        [
            round_json(question("Who?", "Both")),
            checklist_json(False),
            round_json(),
            story_json(),
        ]
    )
    start(graph, config)
    result = graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)

    assert interrupt_payload(result)["gaps"]
    final = graph.invoke(Command(resume={"action": "close"}), config)

    assert final["outcome"] == "closed_with_gaps"


def contradiction(explicit: bool = False, item: int | None = None) -> dict:
    return {
        "decision": 1,
        "item": item,
        "new_statement": "Each person has their own",
        "explicit_change": explicit,
        "question": "Shared or per person?",
    }


def reply_json(*entries: dict, contradictions: list[dict] | None = None) -> str:
    return json.dumps({"items": list(entries), "contradictions": contradictions or []})


def start_with_one_decision(make_graph, config, *after: str):
    """Round 1 confirms "Shared" with an "ok"; round 2 waits for the reply that follows."""
    graph, llm = make_graph(
        [
            round_json(question("Whose are they?", "Shared"), question("Which benefit?")),
            round_json(question("Which benefit?")),
            *after,
        ]
    )
    graph.invoke({"card_id": 39}, config)
    graph.invoke(Command(resume={"action": "reply", "text": "ok"}), config)
    return graph, llm


def send(graph, config, text: str):
    return graph.invoke(Command(resume={"action": "reply", "text": text}), config)


def test_a_contradiction_is_asked_and_neither_answer_is_a_rule(make_graph, store, config):
    graph, llm = start_with_one_decision(
        make_graph,
        config,
        reply_json(
            {"id": 1, "status": "answered", "answer": "Each person has their own"},
            contradictions=[contradiction(item=1)],
        ),
        round_json(question("How is success seen?")),
    )

    result = send(graph, config, "Each person has their own")

    items = result["__interrupt__"][0].value["items"]
    assert items[0]["question"] == "Shared or per person?"
    assert items[0]["blocking"] and items[0]["proposal"] is None
    assert [d["decision"] for d in result["decisions"]] == ["Shared"]
    saved = store.files[(39, "refinement.md")]
    assert "Contradictions to resolve" in saved
    assert "Whose are they? -> Shared" not in saved
    # The second reply is read against the decisions, with the stronger model.
    assert "1. Whose are they? -> Shared" in llm.calls[2][0]
    assert llm.calls[2][1] == "Medium"


def test_answering_a_contradiction_replaces_the_earlier_decision(make_graph, config):
    graph, _ = start_with_one_decision(
        make_graph,
        config,
        reply_json(contradictions=[contradiction()]),
        round_json(),
        reply_json({"id": 1, "status": "answered", "answer": "Each person has their own"}),
        checklist_json(True),
    )
    send(graph, config, "Each person has their own")

    result = send(graph, config, "1. Each one has their own")

    assert result["conflicts"] == []
    assert [d["decision"] for d in result["decisions"]] == ["Each person has their own"]
    assert result["__interrupt__"][0].value["kind"] == "close"


def test_an_ok_does_not_settle_a_contradiction(make_graph, config):
    graph, _ = start_with_one_decision(
        make_graph,
        config,
        reply_json(contradictions=[contradiction()]),
        round_json(),
        reply_json(),
        round_json(),
    )
    send(graph, config, "Each person has their own")

    result = send(graph, config, "ok")

    assert result["__interrupt__"][0].value["items"][0]["question"] == "Shared or per person?"
    assert len(result["conflicts"]) == 1


def test_an_explicit_change_replaces_the_decision_without_asking(make_graph, config):
    graph, _ = start_with_one_decision(
        make_graph,
        config,
        reply_json(contradictions=[contradiction(explicit=True)]),
        round_json(question("Which benefit?")),
    )

    result = send(graph, config, "I change my mind: each person has their own")

    assert [d["decision"] for d in result["decisions"]] == ["Each person has their own"]
    assert result["conflicts"] == []


def test_the_story_is_asked_to_translate_the_open_questions(make_graph, config):
    graph, llm = make_graph(
        [
            round_json(question("Whose are they?", "Shared")),
            checklist_json(False, ["¿Qué beneficio buscan?"]),
            round_json(),
            story_json(),
        ]
    )
    graph.invoke({"card_id": 39}, config)
    send(graph, config, "ok")

    graph.invoke(Command(resume={"action": "close"}), config)

    story_prompt = llm.calls[-1][0]
    assert "Write everything in English" in story_prompt
    assert "translated to English" in story_prompt


def test_leaving_a_question_out_of_scope_is_never_a_contradiction(make_graph, config):
    graph, _ = start_with_one_decision(
        make_graph,
        config,
        reply_json(contradictions=[contradiction(item=1)]),
        checklist_json(True),
    )

    result = send(graph, config, "1. Out of scope for now.")

    assert result["conflicts"] == []
    assert [d["decision"] for d in result["decisions"]] == ["Shared"]
    assert result["__interrupt__"][0].value["kind"] == "close"
