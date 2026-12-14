# Use the shopping list in the supermarket without a network connection

**Work item:** #47 (no link available; tracker not accessible in this run)
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to use the shared shopping list on my phone in the supermarket even when there is no network connection, so that the household can finish its shopping without depending on the signal inside the store and nothing marked is lost.

## Context and problem

- From the work item #47: only the title is available ("Use the shopping list in the supermarket without a network connection"). There is no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu"; #40 "Manage the household shopping list"; "Plan the weekly menu"; "Shared recipe book". This story does not take over what #39 (creating the list) and #40 (managing the list) cover.

## Business rules

- Either person in the household, each on their own phone, can use the same shared household shopping list.
- Without a network connection, a person can:
  - open the shopping list;
  - mark items as bought;
  - add items by hand.
- Without a network connection, a person cannot:
  - generate or regenerate the list from the weekly menu; the person is told that this needs a connection;
  - delete items;
  - clear the list.
- The list available without connection is the last version the phone received while it was online.
- If the phone has never opened the list while online, the person is told that the list is not available yet and that they must connect once first.
- Changes made without connection are kept on the phone and sent to the household automatically when the connection returns, without the person doing anything.
- While offline, the person sees a clear notice that they are working without connection and that changes are pending to be sent.
- If both people mark the same item as bought while offline, it stays bought once. This is not a conflict.
- If one person marks an item as bought and the other unmarks it, the most recent change wins once both are back online.
- Success: the household can finish its shopping even when the supermarket has no signal, and nothing marked is lost.

## Acceptance criteria

### Happy path

- Given the phone has received the list while online, when the person opens the list without connection, then they see the last version the phone received and a notice that they are working without connection.
- Given the person is offline, when they mark an item as bought, then it shows as bought on their phone and the notice shows that changes are pending to be sent.
- Given the person is offline, when they add an item by hand, then it appears in their list and is pending to be sent.
- Given changes are pending on the phone, when the connection returns, then they are sent to the household automatically and the person does nothing.
- Given both people marked the same item as bought while offline, when both are back online, then the item is bought, shown once and with no conflict.
- Given one person marked an item as bought and the other unmarked it while offline, when both are back online, then the most recent change decides the state of the item.

### Errors

- Given the person is offline, when they try to generate or regenerate the list from the weekly menu, then it is not done and they see a message saying it needs a connection.
- Given the person is offline, when they try to delete an item or clear the list, then it is not done and they are told it needs a connection.
- Given the phone has never opened the list while online, when the person opens it offline, then they see a message saying the list is not available yet and that they must connect once first.

### Edge cases

- Given the phone is offline and the list has never been received, when the person tries to mark or add an item, then nothing can be done, because the list is not available yet (see the error above).

## Out of scope

- Changing the weekly menu or the recipes without a connection.
- Generating or regenerating the list, deleting items and clearing the list without a connection (they need a connection).
- Creating the list from the menu (#39) and managing its content (#40), which belong to other items.
- Decided "out of scope for now" by the user in round 2. This story defines no behavior for them:
  - what happens to offline changes when the household deleted items, cleared or regenerated the list in the meantime (so "nothing marked is lost" is guaranteed for the situations described in the rules, not for this one);
  - showing when the offline version of the list was last updated;
  - what the person sees once the pending changes have been sent;
  - any special treatment of lines without quantity or unit, such as "sal al gusto";
  - what happens when both people add the same item by hand while offline.

## Confirmed decisions

- Both members of the household use the same list, each on their own phone (round 1).
- Offline: open the list, mark items as bought and add items by hand. Online only: generate or regenerate from the menu, delete items and clear the list. Menu and recipe changes offline are out of scope (round 1).
- Same item marked by both: stays bought, no conflict. Mark versus unmark: the most recent change wins (round 1).
- The offline list is the last version received while online. If never loaded: a message to connect once first (round 1).
- Offline changes are kept on the phone and sent automatically on reconnection. An offline notice with pending changes is shown (round 1).
- The five points of round 2 are out of scope for now (round 2).

## Pending proposals

None.

## Open questions

None. Non-blocking, solved during technical planning: how "most recent" is determined between two phones.

## Dependencies

- #39 provides the list and #40 manages it. This story depends on the list existing and being shared in the household.
