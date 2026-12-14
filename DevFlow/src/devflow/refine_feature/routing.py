from langgraph.graph import END

from devflow.refine_feature.rules import round_added_nothing
from devflow.refine_feature.state import RefineState

MAX_ROUNDS = 6


def _next_or_end(state: RefineState, next_node: str) -> str:
    return END if state.get("error") else next_node


def route_after_read_context(state: RefineState) -> str:
    return _next_or_end(state, "round")


def route_after_round(state: RefineState) -> str:
    if state.get("error"):
        return END
    if state.get("outcome") == "stalled":
        # Nothing new to ask: the user decides whether to close with the gaps listed.
        return "confirm_close" if state.get("decisions") else END
    return "save_progress"


def route_after_save_progress(state: RefineState) -> str:
    return _next_or_end(state, "human_reply")


def route_after_apply(state: RefineState) -> str:
    if state.get("error") or state.get("outcome") == "stopped":
        return END
    return "checklist"


def route_after_checklist(state: RefineState) -> str:
    if state.get("error"):
        return END
    if state.get("ready"):
        return "confirm_close"
    if state.get("round_number", 0) >= MAX_ROUNDS:
        # No more rounds: the user decides whether to close with the gaps listed.
        return "confirm_close" if state.get("decisions") else END
    if state.get("conflicts"):
        # A contradiction is always asked while there are rounds left.
        return "round"
    if round_added_nothing(state):
        # Another round is unlikely to help: offer to close before spending it.
        return "confirm_close"
    return "round"


def route_after_confirm_close(state: RefineState) -> str:
    if state.get("close_action") == "close":
        return "compose"
    if state.get("outcome") == "stalled" or state.get("round_number", 0) >= MAX_ROUNDS:
        return END
    return "round"
