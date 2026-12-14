from typing import Any
from urllib.parse import quote

import httpx

from devflow.shared.errors import ClientError
from devflow.shared.html_text import html_to_text
from devflow.shared.tracker import Card, CardDetails, ParentCard, RelatedCard

API_VERSION = "7.1"
FIELD_TITLE = "System.Title"
FIELD_TYPE = "System.WorkItemType"
FIELD_DESCRIPTION = "System.Description"
FIELD_REPRO_STEPS = "Microsoft.VSTS.TCM.ReproSteps"  # What a Bug has instead of a description.
FIELD_ACCEPTANCE = "Microsoft.VSTS.Common.AcceptanceCriteria"
PARENT_LINK = "System.LinkTypes.Hierarchy-Reverse"
CHILD_LINK = "System.LinkTypes.Hierarchy-Forward"
MAX_BATCH = 200
DEFAULT_TIMEOUT_SECONDS = 30.0


class HttpAdoClient:
    """Client for the Azure DevOps REST API (Basic auth with a PAT)."""

    def __init__(
        self,
        organization: str,
        project: str,
        pat: str,
        http_client: httpx.Client | None = None,
        timeout: float = DEFAULT_TIMEOUT_SECONDS,
    ) -> None:
        self._organization = organization
        self._project = project
        self._auth = httpx.BasicAuth("", pat)
        self._http = http_client or httpx.Client()
        self._timeout = timeout

    def get_card(self, card_id: int) -> Card:
        params = {"fields": f"{FIELD_TITLE},{FIELD_TYPE}"}
        return self._parse_card(card_id, self._get(f"workitems/{card_id}", params, card_id))

    def get_card_details(self, card_id: int) -> CardDetails:
        item = self._get_item(card_id)
        warnings: list[str] = []
        parent: ParentCard | None = None
        siblings: tuple[RelatedCard, ...] = ()

        parent_ids = _linked_ids(item, PARENT_LINK)
        if parent_ids:
            try:
                parent_item = self._get_item(parent_ids[0])
                fields = parent_item["fields"]
                parent = ParentCard(
                    id=parent_ids[0],
                    title=fields[FIELD_TITLE],
                    description=_description(fields),
                    acceptance_criteria=html_to_text(fields.get(FIELD_ACCEPTANCE) or ""),
                )
                sibling_ids = [i for i in _linked_ids(parent_item, CHILD_LINK) if i != card_id]
                siblings = self._get_titles(sibling_ids[:MAX_BATCH])
            except ClientError as exc:
                warnings.append(f"The parent item or its children could not be read: {exc}")
            except (KeyError, TypeError):
                warnings.append("The parent item has an unexpected format.")

        fields = item["fields"]
        return CardDetails(
            description=_description(fields),
            acceptance_criteria=html_to_text(fields.get(FIELD_ACCEPTANCE) or ""),
            parent=parent,
            siblings=siblings,
            warnings=tuple(warnings),
        )

    def _get_item(self, card_id: int) -> dict[str, Any]:
        """A work item with its fields and links (the API does not accept `fields` with links)."""
        response = self._get(f"workitems/{card_id}", {"$expand": "relations"}, card_id)
        try:
            data = response.json()
            if not isinstance(data["fields"], dict):
                raise TypeError
        except (ValueError, KeyError, TypeError) as exc:
            raise ClientError(
                "The Azure DevOps response does not have the expected format."
            ) from exc
        return data

    def _get_titles(self, ids: list[int]) -> tuple[RelatedCard, ...]:
        if not ids:
            return ()
        params = {
            "ids": ",".join(str(i) for i in ids),
            "fields": FIELD_TITLE,
            "errorPolicy": "omit",
        }
        response = self._get("workitems", params, ids[0])
        try:
            # A deleted or forbidden item comes back as null with `errorPolicy=omit`.
            return tuple(
                RelatedCard(id=item["id"], title=item["fields"][FIELD_TITLE])
                for item in response.json()["value"]
                if item
            )
        except (ValueError, KeyError, TypeError) as exc:
            raise ClientError(
                "The Azure DevOps response does not have the expected format."
            ) from exc

    def _get(self, path: str, params: dict[str, str], card_id: int) -> httpx.Response:
        url = (
            f"https://dev.azure.com/{quote(self._organization, safe='')}"
            f"/{quote(self._project, safe='')}/_apis/wit/{path}"
        )
        params = {**params, "api-version": API_VERSION}

        try:
            response = self._http.get(url, params=params, auth=self._auth, timeout=self._timeout)
        except httpx.TimeoutException as exc:
            raise ClientError("Azure DevOps did not respond in time.") from exc
        except httpx.HTTPError as exc:
            raise ClientError(f"Could not connect to Azure DevOps: {exc}") from exc

        if response.status_code == 404:
            raise ClientError(f"Card {card_id} does not exist in Azure DevOps.")
        # With an invalid PAT, ADO sometimes answers 203 with the HTML login page.
        if response.status_code in (203, 401, 403):
            raise ClientError("Azure DevOps rejected the credentials. Check ADO_PAT.")
        if response.status_code != 200:
            raise ClientError(f"Azure DevOps answered with status {response.status_code}.")
        return response

    @staticmethod
    def _parse_card(card_id: int, response: httpx.Response) -> Card:
        try:
            fields = response.json()["fields"]
            return Card(id=card_id, title=fields[FIELD_TITLE], type=fields[FIELD_TYPE])
        except (ValueError, KeyError, TypeError) as exc:
            raise ClientError(
                "The Azure DevOps response does not have the expected format."
            ) from exc


def _description(fields: dict[str, Any]) -> str:
    return html_to_text(fields.get(FIELD_DESCRIPTION) or fields.get(FIELD_REPRO_STEPS) or "")


def _linked_ids(item: dict[str, Any], link_type: str) -> list[int]:
    """Ids of the linked items. Only the id is taken from the URL: it is never followed."""
    ids = []
    for relation in item.get("relations") or []:
        tail = str(relation.get("url", "")).rsplit("/", 1)[-1]
        if relation.get("rel") == link_type and tail.isdigit():
            ids.append(int(tail))
    return ids
