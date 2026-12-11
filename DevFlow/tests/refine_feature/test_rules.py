import pytest

from devflow.refine_feature.rules import (
    apply_classification,
    classify_trivial,
    clean_proposal,
    confirm_proposals,
    drop_repeated,
    exclude_all,
    is_plain_ok,
    is_plain_out_of_scope,
    is_valid_story,
    normalize_questions,
    parse_json,
    parse_numbered,
    render_refinement,
    uncovered_questions,
)
from devflow.shared.errors import ClientError


def item(id: int, proposal: str | None = None, blocking: bool = True, status: str = "pending"):
    return {
        "id": id,
        "question": f"Question {id}",
        "proposal": proposal,
        "source": None,
        "blocking": blocking,
        "status": status,
    }


@pytest.mark.parametrize("text", ["ok", "OK.", "¡Vale!", " de acuerdo ", "sí"])
def test_is_plain_ok_accepts_short_agreements(text):
    assert is_plain_ok(text)


@pytest.mark.parametrize("text", ["ok a la 1", "la 2 no", "ok pero cambia la 3", ""])
def test_is_plain_ok_rejects_partial_replies(text):
    assert not is_plain_ok(text)


def test_parse_json_rejects_text_that_is_not_json():
    with pytest.raises(ClientError):
        parse_json("not json")


def test_parse_json_rejects_json_that_is_not_an_object():
    with pytest.raises(ClientError):
        parse_json("[1, 2]")


def test_normalize_questions_numbers_them_and_caps_at_the_maximum():
    raw = [
        {"question": f"q{n}", "proposal": None, "source": None, "blocking": True} for n in range(12)
    ]

    items = normalize_questions(raw)

    assert [i["id"] for i in items] == [1, 2, 3, 4, 5, 6, 7, 8]


def test_normalize_questions_treats_a_missing_blocking_flag_as_blocking():
    items = normalize_questions([{"question": "q"}])

    assert items[0]["blocking"] is True


def test_normalize_questions_drops_empty_questions_and_empty_proposals():
    items = normalize_questions([{"question": " "}, {"question": "q", "proposal": ""}])

    assert len(items) == 1
    assert items[0]["proposal"] is None


def test_confirm_proposals_confirms_only_questions_with_a_proposal():
    decisions, remaining = confirm_proposals([item(1, "yes"), item(2)], [], round_number=1)

    assert [d["decision"] for d in decisions] == ["yes"]
    assert [i["id"] for i in remaining] == [2]


def test_apply_classification_rejection_is_not_a_confirmation_and_blocks():
    decisions, excluded, remaining = apply_classification(
        [item(1, "yes", blocking=False)],
        [{"id": 1, "status": "rejected", "answer": None}],
        [],
        [],
        round_number=1,
    )

    assert decisions == []
    assert remaining[0]["status"] == "rejected"
    assert remaining[0]["blocking"] is True


def test_apply_classification_confirmed_without_proposal_stays_pending():
    decisions, excluded, remaining = apply_classification(
        [item(1)], [{"id": 1, "status": "confirmed", "answer": None}], [], [], round_number=1
    )

    assert decisions == []
    assert len(remaining) == 1


def test_apply_classification_answered_uses_the_answer_text():
    decisions, excluded, remaining = apply_classification(
        [item(1)],
        [{"id": 1, "status": "answered", "answer": "Both can"}],
        [],
        [],
        round_number=2,
    )

    assert decisions == [{"question": "Question 1", "decision": "Both can", "round": 2}]
    assert remaining == []


def test_apply_classification_answered_with_empty_answer_stays_pending():
    decisions, excluded, remaining = apply_classification(
        [item(1)], [{"id": 1, "status": "answered", "answer": " "}], [], [], round_number=1
    )

    assert decisions == []
    assert len(remaining) == 1


def test_apply_classification_ignores_unknown_ids_and_keeps_unmentioned_pending():
    decisions, excluded, remaining = apply_classification(
        [item(1, "yes"), item(2, "no")],
        [{"id": 9, "status": "confirmed", "answer": None}, {"id": 1, "status": "confirmed"}],
        [],
        [],
        round_number=1,
    )

    assert [d["decision"] for d in decisions] == ["yes"]
    assert [i["id"] for i in remaining] == [2]


def test_apply_classification_survives_a_malformed_classification():
    decisions, excluded, remaining = apply_classification(
        [item(1, "yes")], "garbage", [], [], round_number=1
    )

    assert decisions == []
    assert len(remaining) == 1


def test_render_refinement_lists_decisions_and_open_questions():
    text = render_refinement(
        {
            "card_id": 39,
            "card_title": "Shopping list",
            "round_number": 2,
            "decisions": [{"question": "Who?", "decision": "Both", "round": 1}],
            "items": [item(1, "yes")],
        }
    )

    assert "# Refinement of #39: Shopping list" in text
    assert "- Who? -> Both (round 1)" in text
    assert "1. [blocking] Question 1 Proposal, pending confirmation: yes" in text


@pytest.mark.parametrize(
    "text", ["Fuera de alcance por ahora.", "out of scope", " Fuera de alcance! "]
)
def test_is_plain_out_of_scope_accepts_short_exclusions(text):
    assert is_plain_out_of_scope(text)


@pytest.mark.parametrize("text", ["ok", "fuera de alcance, pero solo la 2", "1. fuera de alcance"])
def test_is_plain_out_of_scope_rejects_anything_else(text):
    assert not is_plain_out_of_scope(text)


def test_parse_numbered_reads_the_lines_that_start_with_a_number():
    text = "1. ok\n2) Fuera de alcance por ahora.\nsin numero\n3.  Si, ambos"

    assert parse_numbered(text) == {1: "ok", 2: "Fuera de alcance por ahora.", 3: "Si, ambos"}


def test_classify_trivial_reads_ok_and_out_of_scope_lines_in_code():
    items = [item(1, "yes"), item(2), item(3)]

    entries = classify_trivial(items, "1. ok\n2. Fuera de alcance por ahora.\n3. depende del dia")

    assert entries[1]["status"] == "confirmed"
    assert entries[2]["status"] == "out_of_scope"
    assert 3 not in entries


def test_classify_trivial_ignores_numbers_that_are_not_questions():
    assert classify_trivial([item(1)], "9. ok") == {}


def test_exclude_all_turns_every_open_question_into_an_exclusion():
    excluded, remaining = exclude_all([item(1), item(2)], [], round_number=3)

    assert [e["question"] for e in excluded] == ["Question 1", "Question 2"]
    assert remaining == []


def test_apply_classification_out_of_scope_is_an_exclusion_not_a_decision():
    decisions, excluded, remaining = apply_classification(
        [item(1)], [{"id": 1, "status": "out_of_scope", "answer": None}], [], [], round_number=2
    )

    assert decisions == []
    assert [e["question"] for e in excluded] == ["Question 1"]
    assert remaining == []


def test_render_refinement_lists_the_exclusions_apart_from_the_decisions():
    text = render_refinement(
        {
            "card_id": 39,
            "decisions": [],
            "out_of_scope": [{"question": "Pantry?", "decision": "Out", "round": 2}],
            "items": [],
        }
    )

    assert "## Out of scope (chosen by the user)" in text
    assert "- Pantry? (round 2)" in text


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (
            "Both can generate it. Es solo una propuesta que hay que confirmar.",
            "Both can generate it.",
        ),
        ("Both can generate it (pendiente de confirmar).", "Both can generate it."),
        ("The list is shared. This is only a proposal, to be confirmed.", "The list is shared."),
        (
            "Sumar las cantidades si la unidad coincide.",
            "Sumar las cantidades si la unidad coincide.",
        ),
        ("Es solo una propuesta.", None),
    ],
)
def test_clean_proposal_removes_the_pending_disclaimers(raw, expected):
    assert clean_proposal(raw) == expected


def test_normalize_questions_cleans_the_disclaimer_of_each_proposal():
    items = normalize_questions(
        [{"question": "Who?", "proposal": "Both. (pendiente de confirmar)", "blocking": True}]
    )

    assert items[0]["proposal"] == "Both."


def test_drop_repeated_removes_a_question_that_is_already_confirmed():
    items = [item(1), item(2)]
    items[0]["question"] = "¿Quién puede generar la lista de la compra?"
    items[1]["question"] = "¿Qué pasa si el menú está vacío?"
    decisions = [{"question": "¿Quién puede generar la lista?", "decision": "Both", "round": 1}]

    kept = drop_repeated(items, decisions, [])

    assert [i["question"] for i in kept] == ["¿Qué pasa si el menú está vacío?"]
    assert kept[0]["id"] == 1


def test_drop_repeated_removes_a_question_that_was_set_out_of_scope():
    items = [item(1)]
    items[0]["question"] = "Should the list subtract what is at home?"
    excluded = [
        {"question": "Should the list subtract what is at home?", "decision": "x", "round": 1}
    ]

    assert drop_repeated(items, [], excluded) == []


def test_drop_repeated_removes_duplicates_inside_the_same_round():
    first, second = item(1), item(2)
    first["question"] = "Who can generate the list?"
    second["question"] = "Who can generate the list ?"

    assert len(drop_repeated([first, second], [], [])) == 1


def test_drop_repeated_keeps_questions_that_are_different():
    first, second = item(1), item(2)
    first["question"] = "Who can generate the list?"
    second["question"] = "What happens when the menu is empty?"

    assert len(drop_repeated([first, second], [], [])) == 2


def test_render_refinement_shows_the_ready_status_when_it_is_closed():
    text = render_refinement({"card_id": 1, "decisions": [], "items": []}, ready=True)

    assert "**Status:** Ready for technical planning" in text


def test_uncovered_questions_returns_only_the_questions_of_uncovered_areas():
    areas = [
        {"area": "actors", "status": "covered", "question": None},
        {"area": "lifecycle", "status": "uncovered", "question": "When does it expire?"},
        {"area": "errors", "status": "uncovered", "question": None},
        {"area": "edge_cases", "status": "not_applicable", "question": None},
    ]

    assert uncovered_questions(areas) == [
        "When does it expire?",
        "The area 'errors' is not covered.",
    ]


def test_uncovered_questions_survives_a_malformed_value():
    assert uncovered_questions("garbage") == []


def test_is_valid_story_accepts_a_title_with_sections():
    assert is_valid_story("# Story\n\n## User story\nAs a x\nI want y\nSo that z\n")


@pytest.mark.parametrize(
    "text", ["", "placeholder", "# Story", "# Story\n\n## One\nline", "No title\n## A\nb\nc\nd"]
)
def test_is_valid_story_rejects_degenerate_answers(text):
    assert not is_valid_story(text)
