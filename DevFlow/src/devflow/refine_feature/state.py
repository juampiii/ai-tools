import operator
from typing import Annotated, NotRequired, TypedDict


class Item(TypedDict):
    """A question of a round that is not resolved yet."""

    id: int
    question: str
    proposal: str | None
    source: str | None
    blocking: bool
    status: str  # "pending" or "rejected"
    # Set when the question asks which of two contradictory answers wins: the decision it is about.
    conflict: NotRequired[int]


class Decision(TypedDict):
    """A business decision confirmed by the user."""

    question: str
    decision: str
    round: int


class Conflict(TypedDict):
    """A reply that contradicts a confirmed decision and does not clearly ask to change it."""

    decision: int  # Position of the earlier decision in `decisions`.
    new: str  # What the user said now.
    question: str  # Asks which of the two wins, in the user's language.


class RefineState(TypedDict, total=False):
    card_id: int
    card_title: str
    extra_context: str
    overwrite: bool
    context: str
    warnings: list[str]  # Parts of the tracker context that could not be read.
    round_number: int
    summary: str
    items: list[Item]
    decisions: list[Decision]
    out_of_scope: list[Decision]
    conflicts: list[Conflict]
    reply: dict
    ready: bool
    missing: list[str]
    close_action: str
    saved_path: str
    story_path: str
    outcome: str  # "ready" when the story was written, "stopped" when the user paused
    usage: Annotated[list[dict], operator.add]
    error: str | None
