# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to use the shopping list on my phone when there is no network connection in the supermarket, so that the household can finish its shopping and nothing marked is lost.

## Context and problem
Work item #47 belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket, where there may be no signal. The work item has only a title and no further description.

Success is that the household can finish its shopping even when the supermarket has no signal, and nothing marked is lost.

## Business rules
- Both the owner and their partner can use the shopping list without a connection, with the same capabilities.
- Without a connection, either person can open the shopping list and mark items as bought.
- Without a connection, either person can add items by hand.
- Deleting items and clearing the list are only allowed with a connection.
- Generating or regenerating the list from the weekly menu is not possible without a connection. The user sees a message saying it needs a connection.
- The list available without a connection is the last version the phone received while it was online.
- If the phone has never opened the list while online, the person sees a message saying the list is not available yet and that they must connect at least once.
- Changes made without a connection are kept on the phone. They are sent to the household automatically when the connection comes back, without the user doing anything.
- Items added by hand without a connection are sent to the household automatically when the connection comes back, and the other person sees them in their list.
- If both people mark the same item as bought while offline, it simply stays bought once. This is not treated as a conflict.
- If one person marks an item as bought and the other unmarks it, the most recent change wins when both are back online.
- While there is no connection, the person sees a clear notice that they are working offline and that there are changes pending to be sent.

## Acceptance criteria
### Happy path
- Given the phone received the shopping list while online and now has no connection, when either the owner or their partner opens the list, then they see the last version the phone received while online.
- Given the phone has no connection and the list is open, when the person marks an item as bought, then the item shows as bought and the change is kept on the phone.
- Given the phone has no connection and the list is open, when the person adds an item by hand, then the item appears in the list and is kept on the phone.
- Given the phone has no connection, when the person views the list, then they see a clear notice that they are working offline and that there are changes pending to be sent.
- Given changes were made on the phone without a connection, when the connection comes back, then the changes are sent to the household automatically without the user doing anything.
- Given one person added items by hand without a connection, when the connection comes back, then the other person sees those items in their list.

### Errors
- Given the phone has no connection, when the person tries to generate or regenerate the list from the weekly menu, then it is not done and the person sees a message saying it needs a connection.
- Given the phone has never opened the shopping list while online, when the person opens the list without a connection, then they see a message saying the list is not available yet and that they must connect at least once.
- Given the phone has no connection, when the person tries to delete an item or clear the list, then the action is not allowed.

### Edge cases
- Given both people mark the same item as bought while offline, when both are back online, then the item stays bought once and no conflict is raised.
- Given one person marks an item as bought and the other unmarks it while offline, when both are back online, then the most recent change wins.

## Out of scope
- Changing the weekly menu or the recipes without a connection.
- Defining what happens when a person adds by hand, without a connection, an item that is already in the list (whether it is duplicated, quantities are summed, or the person is warned that it exists).
- Defining a maximum time during which the list saved on the phone remains usable without a connection, or whether it can be used indefinitely.
- Defining what happens to a person's pending changes (items marked or added without a connection) when the other person deletes an item, clears the list or regenerates it with a connection in the meantime.
- Defining whether the person is warned, and what they see, if a change cannot be sent when the connection comes back.

## Confirmed decisions
- Both the owner and their partner can use the shopping list without a connection, with the same capabilities.
- Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. The list available without a connection is the last version the phone received while it was online.
- Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with a connection.
- Success is: the household can finish its shopping even when the supermarket has no signal, and nothing marked is lost.
- Generating or regenerating the list from the weekly menu is not possible without a connection. The user sees a message saying it needs a connection.
- Changing the weekly menu or the recipes without a connection is out of scope for this story.
- Changes made without a connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything.
- If both people mark the same item as bought while offline, it simply stays bought once. This is not treated as a conflict.
- If one person marks an item as bought and the other unmarks it, the most recent change wins when both are back online.
- Items added by hand without a connection are sent to the household automatically when the connection comes back, and the other person sees them in their list.
- If the phone has never opened the list while online, the person sees a message saying the list is not available yet and that they must connect at least once.
- While there is no connection, the person sees a clear notice that they are working offline and that there are changes pending to be sent.
