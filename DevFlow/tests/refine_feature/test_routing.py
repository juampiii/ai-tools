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


def test_route_after_checklist_offers_to_close_with_gaps_after_the_maximum_rounds():
    state = {"ready": False, "round_number": MAX_ROUNDS, "decisions": [{"question": "q"}]}

    assert route_after_checklist(state) == "confirm_close"


def test_route_after_checklist_ends_after_the_maximum_rounds_without_decisions():
    assert route_after_checklist({"ready": False, "round_number": MAX_ROUNDS}) == END


def test_route_after_confirm_close_composes_only_when_the_user_closes():
    assert route_after_confirm_close({"close_action": "close"}) == "compose"
    assert route_after_confirm_close({"close_action": "continue", "ready": True}) == "round"


def test_route_after_confirm_close_continues_when_rounds_are_left():
    state = {"close_action": "continue", "ready": False, "round_number": 2}

    assert route_after_confirm_close(state) == "round"


def test_route_after_confirm_close_ends_when_the_user_declines_and_no_round_is_left():
    state = {"close_action": "continue", "round_number": MAX_ROUNDS}

    assert route_after_confirm_close(state) == END


def test_route_after_checklist_offers_to_close_when_the_round_added_nothing():
    state = {"ready": False, "round_number": 2, "items": [], "decisions": [{"round": 1}]}

    assert route_after_checklist(state) == "confirm_close"


def test_route_after_checklist_asks_again_when_the_round_added_a_decision():
    state = {"ready": False, "round_number": 2, "items": [], "decisions": [{"round": 2}]}

    assert route_after_checklist(state) == "round"


def test_route_after_checklist_asks_again_while_something_is_blocking():
    state = {
        "ready": False,
        "round_number": 2,
        "items": [{"blocking": True}],
        "decisions": [{"round": 1}],
    }

    assert route_after_checklist(state) == "round"


def test_route_after_round_offers_to_close_when_there_is_nothing_new_to_ask():
    assert (
        route_after_round({"outcome": "stalled", "decisions": [{"question": "q"}]})
        == "confirm_close"
    )


def test_route_after_round_ends_when_it_stalls_without_any_decision():
    assert route_after_round({"outcome": "stalled"}) == END


def test_route_after_confirm_close_ends_when_stalled_and_the_user_does_not_close():
    state = {"close_action": "continue", "outcome": "stalled"}

    assert route_after_confirm_close(state) == END
