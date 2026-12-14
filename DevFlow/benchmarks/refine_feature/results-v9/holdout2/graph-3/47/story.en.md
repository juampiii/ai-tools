# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Needs refinement

## User story
As a member of a household (the owner or their partner), I want to open the shopping list and mark items as bought while my phone has no network connection, so that I can do the whole shop with the list in the supermarket even when there is no coverage.

## Context and problem
The owner and their partner share one household. They keep recipes, plan the week's menu and get a shopping list from it. They use the list on a phone in the supermarket, where there may be no signal. Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number). Success means the household can finish the shop even if the supermarket has no signal, and no item that was marked is lost.

## Business rules
- Either member of the household can open the shopping list and mark items as bought while the phone has no network connection. Both have the same permissions.
- The list available offline is the latest version the phone received while it was online.
- Adding items manually is allowed offline.
- Deleting items and clearing the list are only allowed online.
- Changes made offline are kept on the phone. They are sent to the household automatically when the connection returns, without the user doing anything.
- While offline, the user sees a clear notice that they are working offline and that there are changes pending to be sent.
- If both people mark the same item as bought offline, it ends up bought once. This is not treated as a conflict.
- If one person marks an item as bought and the other unmarks it, the most recent change prevails once both have a connection again.

## Acceptance criteria
### Happy path
- Given the phone has the list from a previous online session and has no connection, when either household member opens the shopping list, then the last version received online is shown.
- Given the phone is offline, when a household member marks an item as bought, then the item shows as bought and the change is kept on the phone.
- Given the phone is offline, when a household member adds an item manually, then the item is added to the list on the phone.
- Given the phone is offline, when the user views the list, then a clear notice shows that they are working offline and that changes are pending to be sent.
- Given there are changes made offline, when the connection returns, then the changes are sent to the household automatically, without any action from the user, and no marked item is lost.

### Errors
- Given the phone has never opened the list while online, when the user tries to open it offline, then a message says the list is not available yet and that they must connect once first.
- Given the phone is offline, when the user tries to delete an item or clear the list, then the action is not allowed, because these actions are only allowed online.

### Edge cases
- Given both household members mark the same item as bought while offline, when both phones reconnect, then the item is bought once and no conflict is reported.
- Given one person marks an item as bought offline and the other unmarks it, when both have a connection again, then the most recent change prevails.

## Out of scope
- Changing the weekly menu or the recipes offline.
- What happens to the list on a phone, and to the changes made on it, if the menu changes or a new list is generated while that phone is offline or before it syncs.
- What happens to an offline change (marking or adding an item) when the other person deleted that item or cleared the list online in the meantime.
- What happens to the pending changes on a phone when a person leaves the household.

## Open questions
- While offline, can an item that was already marked as bought be unmarked? Can the name or quantity of an item be edited (remembering that some, like "sal al gusto", have no quantity)?

## Confirmed decisions
- Either member of the household can open the shopping list and mark items as bought while the phone has no network connection.
- The list available offline is the latest version the phone received while it was online.
- Adding items manually is allowed offline, but deleting items and clearing the list are only allowed online.
- The benefit sought is being able to do the whole shop with the list in the supermarket even without coverage.
- Success is that the household can finish the shop even if the supermarket has no signal, and that no marked item is lost.
- Changes made offline are saved on the phone and sent automatically to the household when the connection returns, without the user doing anything.
- Changing the weekly menu or the recipes offline is out of scope for this story.
- If both people mark the same item as bought offline, it ends up bought once and is not treated as a conflict.
- If one person marks an item as bought and the other unmarks it, the most recent change prevails when both have a connection again.
- If the phone has never opened the list online, the user sees a message saying the list is not available yet and that they must connect once first.
- While offline, the user sees a clear notice that they are working offline and that there are changes pending to be sent.
