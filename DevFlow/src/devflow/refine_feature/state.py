import operator
from typing import Annotated, TypedDict


class Item(TypedDict):
    """A question of a round that is not resolved yet."""

    id: int
    question: str
    proposal: str | None
    source: str | None
    blocking: bool
    status: str  # "pending" or "rejected"


class Decision(TypedDict):
    """A business decision confirmed by the user."""

    question: str
    decision: str
    round: int


class RefineState(TypedDict, total=False):
    card_id: int
    card_title: str
    extra_context: str
    overwrite: bool
    context: str
    round_number: int
    summary: str
    items: list[Item]
    decisions: list[Decision]
    out_of_scope: list[Decision]
    reply: dict
    ready: bool
    missing: list[str]
    close_action: str
    saved_path: str
    story_path: str
    outcome: str  # "ready" when the story was written, "stopped" when the user paused
    usage: Annotated[list[dict], operator.add]
    error: str | None
