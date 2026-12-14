from collections.abc import Callable
from typing import Any

import httpx
import pytest

from devflow.shared.errors import ClientError
from devflow.shared.github_client import GitHubRepo, HttpGitHubClient
from devflow.shared.tracker import CardDetails, ParentCard, RelatedCard

REPO = GitHubRepo(owner="acme", name="my-repo")
EPICS = "https://api.github.com/repos/acme/epics"


def make_client(handler: Callable[[httpx.Request], httpx.Response]) -> HttpGitHubClient:
    http = httpx.Client(transport=httpx.MockTransport(handler))
    return HttpGitHubClient(REPO, "gh-secret", http_client=http)


def make_handler(routes: dict[str, Any]):
    def handler(request: httpx.Request) -> httpx.Response:
        answer = routes.get(request.url.path, 404)
        if isinstance(answer, int):
            return httpx.Response(answer)
        return httpx.Response(200, json=answer)

    return handler


ISSUE = "/repos/acme/my-repo/issues/39"


def parent_json(repository_url: str = EPICS) -> dict[str, Any]:
    return {
        "number": 3,
        "title": "Meals",
        "body": "Shared planning",
        "repository_url": repository_url,
    }


def test_get_card_details_reads_the_parent_and_the_sub_issues_of_its_repository():
    routes = {
        ISSUE: {"id": 100, "body": "From the menu"},
        f"{ISSUE}/parent": parent_json(),
        "/repos/acme/epics/issues/3/sub_issues": [
            {"id": 100, "number": 39, "title": "Shopping list"},
            {"id": 101, "number": 40, "title": "Manage the list"},
        ],
    }

    details = make_client(make_handler(routes)).get_card_details(39)

    assert details == CardDetails(
        description="From the menu",
        parent=ParentCard(id=3, title="Meals", description="Shared planning"),
        siblings=(RelatedCard(40, "Manage the list"),),
    )


def test_get_card_details_of_an_issue_without_parent_or_body():
    routes = {ISSUE: {"id": 100, "body": None}}

    assert make_client(make_handler(routes)).get_card_details(39) == CardDetails()


def test_get_card_details_warns_when_the_sub_issues_cannot_be_read():
    routes = {ISSUE: {"id": 100}, f"{ISSUE}/parent": parent_json()}

    details = make_client(make_handler(routes)).get_card_details(39)

    assert details.parent is not None
    assert details.siblings == ()
    assert "could not be read" in details.warnings[0]


def test_get_card_details_does_not_follow_a_repository_url_outside_the_api():
    hosts: list[str] = []
    routes = {ISSUE: {"id": 100}, f"{ISSUE}/parent": parent_json("https://evil.example/repos/x/y")}
    handler = make_handler(routes)

    def recording(request: httpx.Request) -> httpx.Response:
        hosts.append(request.url.host)
        return handler(request)

    details = make_client(recording).get_card_details(39)

    assert details.siblings == ()
    assert set(hosts) == {"api.github.com"}


def test_get_card_details_raises_when_the_issue_cannot_be_read():
    with pytest.raises(ClientError, match="does not exist"):
        make_client(make_handler({})).get_card_details(39)
