# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to open the shopping list and mark products as bought while my phone has no network connection, so that I can do the shopping in the supermarket with the complete list even when there is no coverage, without depending on the network.

## Context and problem
The owner and their partner share one household. They keep recipes, plan the weekly menu and obtain a shopping list from it. The list is used on a phone in the supermarket, where there may be no coverage. The goal is to let the household finish the shopping with the full list without relying on the network.

The list available without connection is the last version the phone received while it was online.

## Business rules
- Any household member (the owner or their partner) has the same abilities with the list while offline.
- Offline, a member can open the shopping list and mark products as bought.
- Offline, a member can add products by hand.
- Deleting products and clearing the list are only allowed with a connection.
- Generating or regenerating the list from the weekly menu is not possible offline. The user sees a message saying a connection is needed.
- The list available offline is the last version the phone received while online.
- If the phone has never opened the list while online, the user sees a message saying the list is not available yet and that they must connect once first.
- While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent.
- Changes made offline are kept on the phone and sent automatically to the household when the connection returns, without the user doing anything.
- No change marked as bought is lost.
- If both members mark the same product as bought offline, it ends up bought once and this is not treated as a conflict.
- If one member marks a product as bought and the other unmarks it, the most recent change wins once both are back online.
- Changes made offline are kept and sent when the connection returns, and no marked product is lost, also when the other member has regenerated or cleared the list or deleted a product in the meantime.

## Acceptance criteria
### Happy path
- Given the phone has opened the list while online and now has no connection, when any household member opens the shopping list, then they see the last version the phone received while online.
- Given the phone has no connection and the list is open, when the member marks a product as bought, then the product shows as bought and the change is kept on the phone.
- Given the phone has no connection, when the member adds a product by hand, then the product appears in the list and the change is kept on the phone.
- Given the phone is working offline, when the member views the list, then they see a notice that they are working without connection and that changes are pending to be sent.
- Given changes were made offline, when the connection returns, then the changes are sent automatically to the household without the user doing anything.
- Given both members marked the same product as bought offline, when both are back online, then the product is bought once and no conflict is shown.
- Given one member marked a product as bought and the other unmarked it, when both are back online, then the most recent change prevails.

### Errors
- Given the phone has never opened the list while online and has no connection, when the user tries to open the list, then they see a message that the list is not available yet and that they must connect once first.
- Given the phone has no connection, when the user tries to generate or regenerate the list from the weekly menu, then they see a message that a connection is needed and the list is not changed.
- Given the phone has no connection, when the user tries to delete a product or clear the list, then the action is not allowed.

### Edge cases
- Given a member has pending offline changes and the other member regenerates or clears the list or deletes a product with a connection, when the first member's connection returns, then the pending changes are kept and sent, and no product marked as bought is lost.

## Out of scope
- Changing the weekly menu or the recipes without a connection.
- Defining what happens when two members add by hand, offline, the same or an equivalent product (for example, "leche"): whether both are shown, they are merged or users are warned.
- Defining what happens when a member marked offline a product that the other member already deleted with a connection (or that disappeared when the list was regenerated or cleared): whether it reappears as bought, the mark is discarded or the person is warned.
- Defining how pending offline changes are combined with a new list when one member regenerates the list with a connection: whether hand-added products and marks on products that still exist are kept.
- Defining the message shown when a person tries to delete a product or clear the list offline, and what is shown if the saved changes cannot be sent to the household when the connection returns.

## Confirmed decisions
- Any household member (the owner or their partner) can open the shopping list and mark products as bought while the phone has no network connection.
- Generating or regenerating the list from the weekly menu is not possible offline; the user sees a message saying a connection is needed.
- Adding products by hand is allowed offline; deleting products and clearing the list are only allowed with a connection.
- The benefit sought is being able to do the shopping in the supermarket with the complete list even without coverage, without depending on the network.
- Success means the household can finish the shopping even if the supermarket has no signal, and no marked change is lost.
- Changes made offline are saved on the phone and sent automatically to the household when the connection returns, without the user doing anything.
- Changing the weekly menu or the recipes offline is out of scope for this story.
- If both members mark the same product as bought offline, it ends up bought once and is not treated as a conflict.
- If one person marks a product as bought and the other unmarks it, the most recent change wins when both are back online.
- The list available offline is the last version the phone received while online.
- If the phone has never opened the list while online, the user sees a message saying the list is not available yet and that they must connect once first.
- While offline, the user sees a clear notice that they are working without connection and that changes are pending to be sent.
- Changes made offline are kept on the phone and sent automatically when the connection returns; no marked product is lost.
