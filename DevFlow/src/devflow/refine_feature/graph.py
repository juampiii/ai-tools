from langgraph.checkpoint.base import BaseCheckpointSaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from devflow.refine_feature.nodes import (
    confirm_close,
    human_reply,
    make_apply,
    make_checklist,
    make_compose,
    make_read_context,
    make_round,
    make_save_progress,
)
from devflow.refine_feature.routing import (
    route_after_apply,
    route_after_checklist,
    route_after_confirm_close,
    route_after_read_context,
    route_after_round,
    route_after_save_progress,
)
from devflow.refine_feature.state import RefineState
from devflow.shared.llm_client import LlmClient
from devflow.shared.story_store import StoryStore
from devflow.shared.tracker import TrackerClient


def build_graph(
    tracker: TrackerClient,
    llm: LlmClient,
    store: StoryStore,
    checkpointer: BaseCheckpointSaver,
    language: str = "Spanish",
) -> CompiledStateGraph:
    builder = StateGraph(RefineState)

    builder.add_node("read_context", make_read_context(tracker, store))
    builder.add_node("round", make_round(llm, language))
    builder.add_node("save_progress", make_save_progress(store))
    builder.add_node("human_reply", human_reply)
    builder.add_node("apply", make_apply(llm, store, language))
    builder.add_node("checklist", make_checklist(llm))
    builder.add_node("confirm_close", confirm_close)
    builder.add_node("compose", make_compose(llm, store))

    builder.add_edge(START, "read_context")
    builder.add_conditional_edges("read_context", route_after_read_context, ["round", END])
    builder.add_conditional_edges(
        "round", route_after_round, ["save_progress", "confirm_close", END]
    )
    builder.add_conditional_edges("save_progress", route_after_save_progress, ["human_reply", END])
    builder.add_edge("human_reply", "apply")
    builder.add_conditional_edges("apply", route_after_apply, ["checklist", END])
    builder.add_conditional_edges(
        "checklist", route_after_checklist, ["confirm_close", "round", END]
    )
    builder.add_conditional_edges(
        "confirm_close", route_after_confirm_close, ["compose", "round", END]
    )
    builder.add_edge("compose", END)

    return builder.compile(checkpointer=checkpointer)
