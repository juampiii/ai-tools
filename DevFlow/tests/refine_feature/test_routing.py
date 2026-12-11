from langgraph.graph import END

from devflow.refine_feature.routing import (
    MAX_ROUNDS,
    route_after_apply,
    route_after_checklist,
    route_after_confirm_close,
    route_after_read_context,
    route_after_round,
    route_after_save_progress,
)


def test_routes_after_a_failure_end_the_graph():
    state = {"error": "boom"}

    assert route_after_read_context(state) == END
    assert route_after_round(state) == END
    assert route_after_save_progress(state) == END
    assert route_after_apply(state) == END
    assert route_after_checklist(state) == END


def test_routes_after_success_follow_the_flow():
    assert route_after_read_context({}) == "round"
    assert route_after_round({}) == "save_progress"
    assert route_after_save_progress({}) == "human_reply"
    assert route_after_apply({}) == "checklist"


def test_route_after_apply_ends_when_the_user_stopped():
    assert route_after_apply({"outcome": "stopped"}) == END


def test_route_after_checklist_asks_to_close_when_ready():
    assert route_after_checklist({"ready": True, "round_number": 1}) == "confirm_close"


def test_route_after_checklist_goes_to_another_round_when_not_ready():
    assert route_after_checklist({"ready": False, "round_number": 1}) == "round"


def test_route_after_checklist_ends_after_the_maximum_number_of_rounds():
    assert route_after_checklist({"ready": False, "round_number": MAX_ROUNDS}) == END


def test_route_after_confirm_close_composes_only_when_the_user_closes():
    assert route_after_confirm_close({"close_action": "close"}) == "compose"
    assert route_after_confirm_close({"close_action": "continue"}) == "round"


def test_route_after_round_ends_when_there_is_nothing_new_to_ask():
    assert route_after_round({"outcome": "stalled"}) == END
