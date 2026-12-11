import json
from uuid import uuid4

import pytest
from langgraph.checkpoint.memory import InMemorySaver

from devflow.refine_feature.graph import build_graph
from devflow.shared.tracker import Card
from tests.fakes import FakeLlmClient, FakeStoryStore, FakeTrackerClient


def question(text: str, proposal: str | None = None, blocking: bool = True) -> dict:
    return {"question": text, "proposal": proposal, "source": None, "blocking": blocking}


def round_json(*questions: dict, summary: str = "Summary") -> str:
    return json.dumps({"summary": summary, "questions": list(questions)})


def checklist_json(ready: bool, missing: list[str] | None = None) -> str:
    return json.dumps({"ready": ready, "missing": missing or []})


def story_json(markdown: str = "# Story") -> str:
    return json.dumps({"markdown": markdown})


def apply_json(*entries: dict) -> str:
    return json.dumps({"items": list(entries)})


@pytest.fixture
def tracker() -> FakeTrackerClient:
    return FakeTrackerClient(card=Card(id=39, title="Generate a shopping list", type="Issue"))


@pytest.fixture
def store() -> FakeStoryStore:
    return FakeStoryStore()


@pytest.fixture
def make_graph(tracker, store):
    def factory(responses: list[str], llm_error: str | None = None):
        llm = FakeLlmClient(responses=responses, error=llm_error)
        graph = build_graph(tracker, llm, store, InMemorySaver())
        return graph, llm

    return factory


@pytest.fixture
def config() -> dict:
    return {"configurable": {"thread_id": str(uuid4())}}
