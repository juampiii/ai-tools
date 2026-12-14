from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Card:
    id: int
    title: str
    type: str


@dataclass(frozen=True)
class RelatedCard:
    id: int
    title: str


@dataclass(frozen=True)
class ParentCard:
    id: int
    title: str
    description: str = ""
    acceptance_criteria: str = ""


@dataclass(frozen=True)
class CardDetails:
    """Business context around a card. What could not be read is explained in `warnings`."""

    description: str = ""
    acceptance_criteria: str = ""
    parent: ParentCard | None = None
    siblings: tuple[RelatedCard, ...] = ()
    warnings: tuple[str, ...] = ()


class TrackerClient(Protocol):
    def get_card(self, card_id: int) -> Card: ...

    def get_card_details(self, card_id: int) -> CardDetails: ...
