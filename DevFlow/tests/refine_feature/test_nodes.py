from devflow.refine_feature.nodes import make_checklist, make_read_context
from devflow.shared.tracker import Card, CardDetails, ParentCard, RelatedCard
from tests.fakes import FakeLlmClient, FakeStoryStore, FakeTrackerClient
from tests.refine_feature.conftest import checklist_json


def decision(text="Both"):
    return {"question": "Who?", "decision": text, "round": 1}


def test_read_context_builds_the_context_from_the_card_and_the_extra_text(tracker):
    result = make_read_context(tracker, FakeStoryStore())(
        {"card_id": 39, "extra_context": "Epic: shared home"}
    )

    assert result["card_title"] == "Generate a shopping list"
    assert "Work item #39" in result["context"]
    assert "Epic: shared home" in result["context"]


def test_read_context_returns_an_error_when_the_tracker_fails():
    tracker = FakeTrackerClient(error="not found")

    result = make_read_context(tracker, FakeStoryStore())({"card_id": 1})

    assert result == {"error": "not found"}


def test_checklist_is_not_ready_while_a_question_blocks_and_does_not_call_the_llm():
    llm = FakeLlmClient(responses=[checklist_json(True)])
    items = [
        {
            "id": 1,
            "question": "Q",
            "proposal": None,
            "source": None,
            "blocking": True,
            "status": "pending",
        }
    ]

    result = make_checklist(llm)({"items": items, "decisions": [decision()]})

    assert result == {"ready": False, "missing": ["Q"]}
    assert llm.calls == []


def test_checklist_is_not_ready_without_decisions_and_does_not_call_the_llm():
    llm = FakeLlmClient(responses=[checklist_json(True)])

    result = make_checklist(llm)({"items": [], "decisions": []})

    assert result["ready"] is False
    assert llm.calls == []


def test_checklist_is_not_ready_when_the_model_says_ready_but_lists_missing_points():
    llm = FakeLlmClient(responses=[checklist_json(True, ["Errors are not covered"])])

    result = make_checklist(llm)({"items": [], "decisions": [decision()]})

    assert result["ready"] is False
    assert result["missing"] == ["Errors are not covered"]


def test_checklist_is_ready_when_the_model_says_so_and_nothing_is_missing():
    llm = FakeLlmClient(responses=[checklist_json(True)])

    result = make_checklist(llm)({"items": [], "decisions": [decision()]})

    assert result["ready"] is True
    assert llm.calls[0][1] == "Medium"


def test_checklist_returns_an_error_when_the_llm_answer_is_not_json():
    llm = FakeLlmClient(responses=["not json"])

    result = make_checklist(llm)({"items": [], "decisions": [decision()]})

    assert "error" in result


def test_checklist_is_not_ready_when_an_area_is_uncovered_even_if_the_model_says_ready():
    llm = FakeLlmClient(responses=[checklist_json(True, uncovered=["Who can remove a member?"])])

    result = make_checklist(llm)({"items": [], "decisions": [decision()]})

    assert result["ready"] is False
    assert result["missing"] == ["Who can remove a member?"]


def test_checklist_prompt_lists_the_areas_to_review():
    llm = FakeLlmClient(responses=[checklist_json(True)])

    make_checklist(llm)({"items": [], "decisions": [decision()]})

    prompt = llm.calls[0][0]
    for area in ("actors", "lifecycle", "ownership_and_data", "benefit_and_success"):
        assert area in prompt


def test_read_context_includes_the_description_the_epic_and_the_siblings():
    details = CardDetails(
        description="From the menu",
        acceptance_criteria="One list per household",
        parent=ParentCard(id=33, title="Meals", description="Two people share a household"),
        siblings=(RelatedCard(40, "Manage the list"),),
    )
    tracker = FakeTrackerClient(card=Card(39, "Shopping list", "Issue"), details=details)

    result = make_read_context(tracker, FakeStoryStore())({"card_id": 39})

    for expected in (
        "From the menu",
        "One list per household",
        "#33: Meals",
        "Two people share a household",
        "#40 Manage the list",
    ):
        assert expected in result["context"]
    assert result["warnings"] == []


def test_read_context_continues_with_a_warning_when_the_context_cannot_be_read():
    tracker = FakeTrackerClient(card=Card(39, "Shopping list", "Issue"), details_error="boom")

    result = make_read_context(tracker, FakeStoryStore())({"card_id": 39})

    assert "error" not in result
    assert "only the title" in result["context"]
    assert "boom" in result["warnings"][0]


def test_read_context_cuts_very_long_fields_and_lists_of_siblings():
    details = CardDetails(
        description="x" * 9000,
        acceptance_criteria="## Inner heading",
        parent=ParentCard(id=1, title="Epic"),
        siblings=tuple(RelatedCard(i, f"Story {i}") for i in range(2, 40)),
    )
    tracker = FakeTrackerClient(card=Card(39, "Shopping list", "Issue"), details=details)

    context = make_read_context(tracker, FakeStoryStore())({"card_id": 39})["context"]

    assert "x" * 4001 not in context
    assert "[cut: the rest was too long]" in context
    assert "and 8 more" in context
    assert "#### Inner heading" in context
