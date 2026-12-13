from devflow.refine_feature.nodes import make_checklist, make_read_context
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
