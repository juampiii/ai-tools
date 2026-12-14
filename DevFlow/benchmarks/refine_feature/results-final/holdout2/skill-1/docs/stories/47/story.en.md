# Use the shopping list in the supermarket without a network connection

**Work item:** #47 (no link available; parent epic #33 "Shared household meal planning and shopping")
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to use the household shopping list on my phone while I am in the supermarket even when I have no network connection, so that I can do the shopping without depending on the signal inside the shop.

## Context and problem

- From the tracker (work item #47): only the title, no description.
- From the parent epic #33: two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Problem: inside a supermarket the connection may be weak or missing, so the list may not be usable exactly when it is needed.
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu"; #40 "Manage the household shopping list"; "Plan the weekly menu"; "Shared recipe book". This story does not repeat what they cover.

## Business rules

- The list available without a connection is the last version the phone received while it was online, with all its lines (name, optional quantity, optional unit).
- Without a connection a member can mark a line as bought, unmark it, and add items by hand.
- Deleting items and clearing the list are only allowed with a connection.
- Generating or regenerating the list from the weekly menu is not possible without a connection.
- Changing the weekly menu or the recipes without a connection is out of scope.
- Changes made without a connection are pending and are sent when the phone is back online.
- If both members mark the same item as bought while offline, it stays bought once. This is not a conflict.
- If one member marks an item as bought and the other unmarks it while offline, the most recent change wins when both are back online.
- While offline, the member sees a clear notice that they are working without a connection and that changes are pending to be sent.
- The first time, the phone needs a connection to receive the list.

## Acceptance criteria

### Happy path

- Given the phone received the list while online and now has no connection, when the member opens the list, then they see the last received version with all its lines, including lines without quantity such as "sal al gusto".
- Given the phone is offline, when the member marks a line as bought, then it shows as bought, and when they unmark it, it shows as not bought.
- Given the phone is offline, when the member adds an item by hand, then it appears in the list.
- Given the phone is offline and has pending changes, when the connection returns, then the changes are sent and the other member sees them.
- Given the phone is offline, when the member looks at the list, then a notice says they are working without a connection and that changes are pending to be sent.

### Errors

- Given the phone is offline, when the member tries to delete an item or clear the list, then it is not done and a message says it needs a connection.
- Given the phone is offline, when the member tries to generate or regenerate the list from the weekly menu, then it is not done and a message says it needs a connection.
- Given the phone never received the list, when the member opens it without a connection, then a message says that the first time it needs a connection.

### Edge cases

- Given both members mark the same item as bought while offline, when both are back online, then the item is bought once, with no conflict.
- Given one member marks an item as bought and the other unmarks it while offline, when both are back online, then the most recent change is the one that remains.

## Out of scope

- Changing the weekly menu or the recipes without a connection.
- Deleting items, clearing the list and generating or regenerating the list without a connection (they are not available offline).
- Editing an existing line (name, quantity or unit) without a connection. This story does not define it.
- The case where one member deletes an item while the other, offline, marked it as bought. This story does not define it.
- The case where both members add the same item by hand while offline. This story does not define it.

## Confirmed decisions

- Round 1, proposal 1: offline the list is the last version received, with all its lines, and marking/unmarking lines is allowed; confirmed with "ok".
- Round 1, proposal 2 (replaced by the user's answer): adding items by hand is allowed offline; deleting and clearing need a connection; generating or regenerating needs a connection and shows a message; menu and recipe changes are out of scope.
- Round 1, proposal 3 (replaced by the user's answer): a double "bought" is not a conflict; bought versus unmarked is resolved by the most recent change.
- Round 1, proposal 4: the first time needs a connection; confirmed with "ok".
- Round 1, proposal 5 (replaced by the user's answer): a notice of working without a connection and of pending changes; the offline list is the last version received online.

- Round 2: editing an existing line offline, an offline mark on an item deleted by the other member, and the same item added by hand by both members offline are all out of scope for now.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- #39 and #40 produce and manage the list that this story makes available offline. Adding items by hand, deleting and clearing the list are covered by #40; this story only decides what is allowed without a connection.
