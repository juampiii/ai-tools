# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a household (the account holder or their partner), I want to use the household shopping list on my phone without a network connection, so that I can do the shopping in the supermarket with the household list, without depending on coverage or mobile data.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the account holder and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. They use the list on a phone in the supermarket, where there may be no signal. Today the list cannot be used without a connection. Success means the household can finish their shopping even when the supermarket has no signal, and nothing marked as bought is lost.

## Business rules
- Either person in the household (the account holder or their partner) has the same possibilities with the list offline.
- Without a connection, the phone shows the last version of the list it received while online.
- Without a connection, either person can mark items as bought and unmark items that were marked as bought.
- Without a connection, either person can add items by hand.
- Deleting items and clearing the list are only allowed with a connection.
- Generating or regenerating the list from the weekly menu requires a connection. If the person tries it offline, they see a message saying so.
- Changes made offline (items marked, unmarked and added) are saved on the phone.
- When the connection returns, the saved changes are sent to the household list automatically, without the person doing anything, and the partner sees them.
- While offline, the person sees a clear notice that they are working offline and that there are changes pending to be sent.
- If one person marks an item as bought and the other unmarks it, the most recent change wins when both are online.
- If both people mark the same item as bought, it ends up marked as bought only once.
- Only the shopping list is covered by this story.

## Acceptance criteria
### Happy path
- Given the phone has received the household list while online and now has no connection, when either the account holder or their partner opens the shopping list, then they see the last version of the list the phone received.
- Given the phone is offline and the list is open, when the person marks an item as bought, then the item shows as bought on the phone and the change is saved on the phone.
- Given the phone is offline and an item is marked as bought, when the person unmarks it, then the item shows as not bought and the change is saved on the phone.
- Given the phone is offline, when the person adds an item by hand, then the item appears in the list on the phone and is saved on the phone.
- Given the phone is offline and has changes pending, when the person looks at the list, then they see a clear notice that they are working offline and that changes are pending to be sent.
- Given changes were made offline and saved on the phone, when the connection returns, then the changes are sent to the household list automatically without the person doing anything, and the partner sees them.

### Errors
- Given the phone is offline, when the person tries to generate or regenerate the list from the weekly menu, then they see a message saying that this requires a connection.
- Given the phone is offline, when the person tries to delete items or clear the list, then the action is not allowed, because these actions are only allowed with a connection.
- Given the phone has never received the household list, when the person opens the shopping list offline, then they see a message saying the list is not available yet and that they must connect once first.

### Edge cases
- Given both people mark the same item as bought on their phones, when their changes reach the household list, then the item is marked as bought only once.
- Given one person marks an item as bought and the other unmarks it, when both are online, then the most recent change wins.

## Out of scope
- Changing the weekly menu or the recipes without a connection.
- Defining what data an item added by hand offline must have, and what happens if an equal item already exists in the list.
- Defining a time limit during which the saved offline list can be used.
- Defining what happens to what a person marked as bought or added by hand offline when the other person regenerates the list online in the meantime.
- Defining what happens when a person marks as bought offline an item that the other person removed from the list online.
- Defining what the person sees, and what they can do to avoid losing what they marked or added, when the changes made offline cannot be sent to the household after the connection returns.

## Confirmed decisions
- Either person in the household (the account holder or their partner) can open the shopping list and mark items as bought while the phone has no connection, with the same possibilities for both.
- The offline list is the last version the phone received while online.
- Generating or regenerating the list from the weekly menu requires a connection, and the user sees a message saying so.
- Adding items by hand is allowed offline. Deleting items and clearing the list are only allowed with a connection.
- Without a connection, either person can unmark an item that was marked as bought, and the change is sent to the household when the connection returns.
- Changes made offline are saved on the phone and sent to the household automatically when the connection returns, without the person doing anything. The partner then sees them.
- If one person marks an item as bought and the other unmarks it, the most recent change wins when both are online.
- If both people mark the same item, it ends up marked as bought only once.
- If the phone has never received the list, the person sees a message saying the list is not available yet and that they must connect once first.
- While offline, the person sees a clear notice that they are working offline and that there are changes pending to be sent.
- Benefit: being able to do the shopping in the supermarket with the household list, without depending on coverage or data on the phone.
- Success means the household can finish their shopping even when the supermarket has no signal, and nothing marked as bought is lost.
- Only the shopping list is in scope. Changing the weekly menu or the recipes without a connection is out of scope.
