# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to use the shared shopping list on my phone when there is no network connection, so that I can do the whole shopping in the supermarket without depending on the connection.

## Context and problem
Work item #47 belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household. They plan the week's menu and obtain a shopping list from it, and they use that list on a phone in the supermarket. Supermarkets may have no signal. Success is that the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost.

## Business rules
- Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. Both have the same permissions.
- The list available without connection is the last version the phone received while it was online.
- Generating or regenerating the list from the weekly menu is not possible without connection. The user sees a message saying it needs a connection.
- Adding items by hand is allowed without connection.
- Deleting items and clearing the list are only allowed with connection.
- Changes made without connection are kept on the phone. When the connection comes back they are sent automatically to the shared list, without the user doing anything, and the partner sees them. No marked item is lost.
- While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent.
- If both people mark the same item as bought while offline, it stays bought once. This is not treated as a conflict.
- If one person marks an item as bought and the other unmarks it, the most recent change wins when both are back online.
- If the phone has never opened the list while online, the user sees a message saying the list is not available yet and that they must connect once first.

## Acceptance criteria
### Happy path
- Given the phone has received the list while online and now has no connection, when either person opens the shopping list, then they see the last version the phone received, along with a notice that they are working without connection and that changes are pending to be sent.
- Given the phone has no connection, when either person marks an item as bought, then the item shows as bought and the change is kept on the phone as pending.
- Given the phone has no connection, when either person adds an item by hand, then the item is added to the list on the phone and kept as a pending change.
- Given changes were made without connection, when the connection comes back, then the changes are sent automatically to the shared list, the partner sees them, and no marked item is lost.

### Errors
- Given the phone has no connection, when the user tries to generate or regenerate the list from the weekly menu, then they see a message saying it needs a connection.
- Given the phone has no connection, when the user tries to delete items or clear the list, then the action is not allowed.
- Given the phone has never opened the list while online, when the user opens it without connection, then they see a message saying the list is not available yet and that they must connect once first.

### Edge cases
- Given both people are offline and both mark the same item as bought, when both are back online, then the item stays bought once and no conflict is raised.
- Given one person marked an item as bought and the other unmarked it, when both are back online, then the most recent change wins.
- Given the connection is lost while the user is marking or adding an item, when the user keeps using the phone, then the change is kept on the phone and sent automatically when the connection comes back.

## Out of scope
- Changing the weekly menu or the recipes without connection.
- Defining whether items without a quantity, such as "sal al gusto", can be viewed and marked as bought offline in the same way as the others.
- Defining a maximum number of items added by hand offline, or a maximum time of offline use before reconnecting.
- Defining what happens on reconnection to a change on an item that the other person removed, or that disappeared when the list was regenerated, while the first person was offline.
- Defining whether the same item added by hand by both people offline (for example "leche") ends up as one line or as duplicates.
- Defining the exact message shown when the user tries to delete items or clear the list offline, and what is shown if an offline change cannot be sent on reconnection.
- Defining whether an item already on the list can be edited (name, quantity or unit) offline.

## Confirmed decisions
- Either person in the household can open the shopping list and mark items as bought while the phone has no network connection.
- The list available without connection is the last version the phone received while it was online.
- Generating or regenerating the list from the weekly menu is not possible without connection; the user sees a message saying it needs a connection.
- Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with connection.
- The benefit is being able to do the whole shopping with the list in the supermarket even without coverage, without depending on the connection.
- Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost.
- Changing the weekly menu or the recipes without connection is out of scope for this story.
- If one person marks an item as bought and the other unmarks it, the most recent change wins when both are back online.
- When the connection returns, changes made offline are sent automatically to the shared list and the partner sees them, without any marked item being lost.
- If both people mark the same item as bought while offline, it simply stays bought once; this is not treated as a conflict.
- While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent.
- If the phone has never opened the list while online, the user sees a message saying the list is not available yet and must connect once first.
- Changes made without connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything.
