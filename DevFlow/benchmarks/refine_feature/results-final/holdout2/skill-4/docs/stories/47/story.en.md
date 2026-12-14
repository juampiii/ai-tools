# Use the shopping list in the supermarket without a network connection

**Work item:** #47 (no link available; tracker extract provided by the user)
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to use the household shopping list on my phone in the supermarket even when there is no network connection, so that I can do the shopping without depending on the signal inside the store.

## Context and problem

- From the work item #47: only the title was provided; there is no description.
- From the parent epic #33 ("Shared household meal planning and shopping"): two people share one household and speak Spanish; they keep recipes, plan the week's menu and obtain a shopping list from it; the list is used on a phone in the supermarket; recipe ingredients have a name, an optional quantity and an optional unit (for example "sal al gusto" has no number).
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book".
- Problem (stated in the title): in the supermarket the connection may be missing or unreliable, and the list must still be usable.

## Business rules

- Either person in the household can use the list offline, each on their own phone.
- Offline, the user can open the list and see all its items, including those without a quantity (such as "sal al gusto").
- Offline, the user can mark items as bought and unmark them.
- Offline, the user can add items by hand.
- Deleting items and clearing the list are only allowed with a connection.
- Generating or regenerating the list from the weekly menu needs a connection; offline, the user sees a message saying so.
- The list is available offline as the phone last saw it with a connection. If it has never been loaded on that phone, a clear message says it cannot be shown yet.
- When the connection returns, changes made offline are shared with the partner automatically. If both marked the same item, it counts as bought. If one marked and the other unmarked, the latest action wins.
- While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent.

## Acceptance criteria

### Happy path

- Given the list was loaded on the phone with a connection, when the phone has no connection and the user opens the list, then they see all its items as last seen, including items without a quantity.
- Given the phone has no connection, when the user marks an item as bought, then it shows as bought; when they unmark it, it shows as not bought.
- Given the phone has no connection, when the user adds an item by hand, then it appears on the list.
- Given the phone has no connection, when the user looks at the list, then a clear notice says they are working without connection and that changes are pending to be sent.
- Given changes were made offline, when the connection returns, then they are shared with the partner without the user doing anything.

### Errors

- Given the phone has no connection, when the user tries to generate or regenerate the list from the weekly menu, then it is not done and a message says a connection is needed.
- Given the phone has no connection, when the user tries to delete an item or clear the list, then it is not done.
- Given the list has never been loaded on the phone, when the user opens it without a connection, then a clear message says it cannot be shown yet.

### Edge cases

- Given both people marked the same item while offline, when both phones are connected again, then the item counts as bought.
- Given one person marked an item and the other unmarked it, when the changes are shared, then the latest action wins.

## Out of scope

- Changing the weekly menu or the recipes without a connection.
- Editing existing items (name, quantity, unit) offline.
- The data an item added by hand offline carries, beyond being added to the list.
- What happens when both people add the same item while offline.
- What happens when one person deletes an item while the other marked it as bought offline.
- When the pending-changes notice disappears and showing when the list was last updated.
- What the user sees when changes cannot be sent after the connection returns.

These were left out by the user ("out of scope for now"), so the story does not define them and planning must not decide them.

## Confirmed decisions

- Round 1: proposals 1, 3 and 4 confirmed as written. Proposal 2 confirmed and extended by the user: adding by hand offline is allowed; deleting and clearing are online only; generating from the menu needs a connection. Proposal 5 replaced by the user's wording (offline notice plus pending-changes notice; last-updated time dropped). Proposal 6 replaced by the user's wording (menu and recipe changes offline are out of scope).
- Round 2: the user placed all six proposals out of scope for now (see "Out of scope").

## Pending proposals

None.

## Open questions

None.

## Dependencies

- #39 produces the list and #40 manages it; this story relies on the list existing and being shared by the household.
- Offline rules for adding, deleting and clearing must stay consistent with #40.
