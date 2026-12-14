# Use the shopping list in the supermarket without a network connection

**Work item:** #47 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to open the household shopping list on my phone, mark items as bought and add items by hand while I have no network connection, so that I can do the shopping in the supermarket even where there is no signal.

## Context and problem

- From the work item #47: only the title, no description.
- From the parent epic #33 "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket.
- From the epic: recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu"; #40 "Manage the household shopping list"; "Plan the weekly menu"; "Shared recipe book".
- Problem: the supermarket may have poor or no signal, so the list could be unusable exactly where it is needed.

## Business rules

1. Either person in the household can open the shopping list and mark items as bought while the phone has no network connection.
2. Adding items by hand is allowed without connection.
3. Deleting items and clearing the list are only allowed with connection.
4. Generating or regenerating the list from the weekly menu is not possible without connection. The user sees a message saying it needs a connection.
5. The list available without connection is the latest version that the phone received while connected. If the phone never received a list, it says the list is not available yet instead of showing an empty list.
6. When both people change the list without connection, their changes are combined once the connection returns. An item marked as bought by either person appears as bought for both. If one person marks and the other unmarks the same item, the most recent action wins.
7. Changes made without connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything.
8. While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent.

## Acceptance criteria

### Happy path

- Given the phone has the latest list and no connection, when either person opens the list, then they see the list and can mark and unmark items as bought.
- Given the phone has no connection, when the person adds an item by hand, then the item appears in the list on their phone.
- Given changes were made without connection, when the connection comes back, then the changes are sent to the household automatically and the partner's list reflects them, without the user doing anything.
- Given both people marked items without connection, when both phones reconnect, then the list for both shows every item marked by either person.
- Given the phone has no connection, when the person looks at the list, then a notice says that they are working without connection and that changes are pending to be sent.

### Errors

- Given no connection, when the person asks to generate or regenerate the list from the weekly menu, then it is not done and a message says it needs a connection.
- Given no connection, when the person tries to delete an item or clear the list, then it is not done.
- Given the phone never received the list, when the person opens it without connection, then it says the list is not available yet and does not show an empty list.

### Edge cases

- Given one person marks an item and the other unmarks the same item without connection, when both reconnect, then the item ends in the state of the most recent action.

## Out of scope

- Changing the weekly menu or the recipes without connection.
- How the lines of the list are shown (name, optional quantity and unit, lines without a number).
- Using the list on devices other than a phone.
- What the user sees when trying to delete or clear without connection (only that it is not done).
- What happens to offline changes on items that another person deleted, cleared or regenerated with connection in the meantime.
- Which data is entered when adding an item by hand.
- Generating the list from the menu (#39) and managing the list with connection (#40).

## Confirmed decisions

- Rules 1 to 8, confirmed by the user in rounds 1 and 2.
- The last three points of Out of scope were left out by the user in round 2 ("out of scope for now"); the first three in round 1 or earlier.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- #39 and #40: this story relies on a list existing and on its being managed there; the boundaries are in the rules and in Out of scope.
