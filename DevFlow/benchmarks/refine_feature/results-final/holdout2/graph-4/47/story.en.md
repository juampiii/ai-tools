# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Needs refinement

## User story
As a person in a household that shares meal planning (the owner or their partner), I want to open the shopping list and mark items as bought when my phone has no network connection, so that the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost.

## Context and problem
The household (the owner and their partner, both Spanish speakers) shares recipes, plans the week's menu and gets a shopping list from it. The list is used on a phone in the supermarket, where there may be no signal. Without a connection, the household must still be able to use the list and keep what they mark.

## Business rules
- Either person in the household can open the shopping list and mark items as bought while the phone has no network connection. Both have the same abilities.
- The list available offline is the last version the phone received while online.
- Changes made offline are kept on the phone. They are sent to the household automatically when the connection returns, without any user action.
- Adding items by hand is allowed offline.
- Deleting items and clearing the list are only allowed with a connection.
- Generating or regenerating the list from the weekly menu is not possible offline.
- While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent.
- If both people mark the same item as bought offline, it stays bought once. This is not treated as a conflict.
- If one person marks an item as bought and the other unmarks it, the most recent change wins once both are back online.

## Acceptance criteria
### Happy path
- Given the phone has received the list while online and now has no connection, when either person opens the list, then they see the last version the phone received.
- Given the phone is offline and the list is open, when the person marks an item as bought, then the change is kept on the phone.
- Given the phone is offline, when the person adds an item by hand, then the item is added and kept on the phone.
- Given the phone is offline, when the person views the list, then they see a clear notice that they are working without connection and that changes are pending to be sent.
- Given changes were made offline, when the connection returns, then the changes are sent to the household automatically without any action from the user, and nothing marked is lost.

### Errors
- Given the phone has never opened the list while online, when the person tries to open it offline, then they see a message saying the list is not available yet and that they must connect once first.
- Given the phone is offline, when the person tries to generate or regenerate the list from the weekly menu, then they see a message saying it needs a connection.
- Given the phone is offline, when the person tries to delete an item or clear the list, then the action is not allowed because it requires a connection.

### Edge cases
- Given both people mark the same item as bought offline on their own phones, when both are back online, then the item stays bought once and no conflict is raised.
- Given one person marks an item as bought offline and the other unmarks it, when both are back online, then the most recent change wins.
- Given the other person deleted an item, cleared the list or regenerated it while the first person was offline, when the first person's connection returns, then their offline changes are still sent automatically and nothing they marked is lost.

## Out of scope
- Changing the weekly menu or the recipes without connection.
- Defining a maximum time for which offline changes are kept on the phone while waiting to be sent, or whether they are kept without limit.
- Defining whether a person can unmark offline an item they marked as bought, or one already marked in the last version received.
- Defining the result when both people add by hand offline the same item, or one that already exists in the list (a single line, summed quantities or a duplicate).
- Defining what the person sees and what happens to an offline change that cannot be applied on reconnection (for example, the item was already deleted by the other person).
- Defining how the person knows, after the connection returns, that their pending changes were sent to the household. Only the pending-changes notice while offline is defined.

## Confirmed decisions
- Either person in the household can open the shopping list and mark items as bought while the phone has no network connection.
- The offline list is the last version the phone received while online.
- Offline changes are kept on the phone and sent to the household automatically when the connection returns, without any user action.
- Adding items by hand is allowed offline. Deleting items and clearing the list require a connection.
- Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost.
- Generating or regenerating the list from the weekly menu is not possible offline; the user sees a message saying it needs a connection.
- Out of scope: changing the weekly menu or the recipes without connection.
- If both people mark the same item as bought offline, it stays bought once; this is not treated as a conflict. If one marks it as bought and the other unmarks it, the most recent change wins once both are back online.
- If the phone has never opened the list while online, the user sees a message saying the list is not available yet and must connect once first.
- While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent.

## Open questions
- Cuando una persona intenta borrar un artículo o vaciar la lista sin conexión, ¿qué debe ver exactamente (por ejemplo, un mensaje que indique que necesita conexión) y qué pasa con la lista, que queda sin cambios?
