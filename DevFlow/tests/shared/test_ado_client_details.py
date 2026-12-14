from collections.abc import Callable
from typing import Any

import httpx
import pytest

from devflow.shared.ado_client import HttpAdoClient
from devflow.shared.errors import ClientError
from devflow.shared.tracker import CardDetails, ParentCard, RelatedCard


def make_client(handler: Callable[[httpx.Request], httpx.Response]) -> HttpAdoClient:
    http = httpx.Client(transport=httpx.MockTransport(handler))
    return HttpAdoClient("org", "project", "pat", http_client=http)


def link(rel: str, item_id: int) -> dict[str, Any]:
    return {"rel": f"System.LinkTypes.{rel}", "url": f"https://elsewhere.example/{item_id}"}


def work_item(title: str, relations: list[dict] | None = None, **fields: str) -> dict[str, Any]:
    named = {"System.Title": title} | {key.replace("_", "."): v for key, v in fields.items()}
    return {"fields": named, "relations": relations or []}


def make_handler(items: dict[int, dict], requests: list[httpx.Request]):
    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        if request.url.path.endswith("/workitems"):
            ids = [int(i) for i in request.url.params["ids"].split(",")]
            value = [{"id": i, **items[i]} if i in items else None for i in ids]
            return httpx.Response(200, json={"value": value})
        item_id = int(request.url.path.rsplit("/", 1)[-1])
        if item_id not in items:
            return httpx.Response(404)
        return httpx.Response(200, json=items[item_id])

    return handler


def test_get_card_details_reads_the_card_the_parent_and_the_siblings():
    items = {
        39: work_item(
            "Shopping list",
            [link("Hierarchy-Reverse", 33), link("Related", 7)],
            System_Description="<p>From the menu</p>",
            Microsoft_VSTS_Common_AcceptanceCriteria="<ul><li>one list</li></ul>",
        ),
        33: work_item(
            "Meals",
            [link("Hierarchy-Forward", i) for i in (39, 40, 41)],
            System_Description="Shared planning",
        ),
        40: work_item("Manage the list"),
    }
    requests: list[httpx.Request] = []

    details = make_client(make_handler(items, requests)).get_card_details(39)

    assert details == CardDetails(
        description="From the menu",
        acceptance_criteria="- one list",
        parent=ParentCard(id=33, title="Meals", description="Shared planning"),
        siblings=(RelatedCard(40, "Manage the list"),),
    )
    # The links only give the ids: the credentials never go to the host they name.
    assert {request.url.host for request in requests} == {"dev.azure.com"}


def test_get_card_details_of_a_bug_without_parent_uses_the_repro_steps():
    items = {5: work_item("Crash", Microsoft_VSTS_TCM_ReproSteps="Open the app")}

    details = make_client(make_handler(items, [])).get_card_details(5)

    assert details == CardDetails(description="Open the app")


def test_get_card_details_warns_when_the_parent_cannot_be_read():
    items = {39: work_item("Shopping list", [link("Hierarchy-Reverse", 33)])}

    details = make_client(make_handler(items, [])).get_card_details(39)

    assert details.parent is None
    assert "33 does not exist" in details.warnings[0]


def test_get_card_details_raises_when_the_card_cannot_be_read():
    with pytest.raises(ClientError, match="does not exist"):
        make_client(make_handler({}, [])).get_card_details(39)
