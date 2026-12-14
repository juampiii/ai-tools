# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Needs refinement

## User story
As a member of a household, I want to open the shopping list and work with it on my phone without a network connection, so that the household can finish the shopping even when the supermarket has no coverage, and nothing that was marked is lost.

## Context and problem
The shopping list is used on a phone in the supermarket. The supermarket may have no coverage. The household (the owner and their partner) must still be able to finish the shopping, and nothing they marked may be lost. The list available without a connection is the last version the phone received while online.

## Business rules
- Any person in the household can open the shopping list and mark products as bought while the phone has no connection. Both people have the same abilities.
- Without a connection, a person can mark and unmark a product, and can add products by hand.
- Deleting products and emptying the list are only allowed with a connection.
- Generating or regenerating the list from the weekly menu is not possible without a connection.
- The list available without a connection is the last version the phone received while online.
- Changes made without a connection are saved on the phone. They are sent automatically to the household when the connection returns, without the user doing anything.
- While offline, the user sees a clear notice that they are working without a connection and that there are changes pending to send.
- If both people mark the same product as bought without a connection, it simply ends up as bought once. This is not treated as a conflict.
- If one person marks a product as bought and the other unmarks it, the most recent change wins once both are online again.

## Acceptance criteria
### Happy path
- Given the phone has previously opened the list while online and now has no connection, when any person in the household opens the shopping list, then they see the last version the phone received while online.
- Given the phone has no connection, when a person marks a product as bought, then the product shows as bought, the change is saved on the phone, and the user sees a notice that they are offline and have changes pending to send.
- Given the phone has no connection and a product is marked as bought, when the person unmarks it, then it shows as not bought and the change is saved on the phone.
- Given the phone has no connection, when a person adds a product by hand, then the product is added to the list and the change is saved on the phone.
- Given there are changes pending to send, when the connection returns, then the changes are sent automatically to the household without the user doing anything.

### Errors
- Given the phone has never opened the list while online, when the person tries to open the list without a connection, then they see a message that the list is not yet available and that they must connect once first.
- Given the phone has no connection, when the person tries to generate or regenerate the list from the weekly menu, then they see a message that a connection is needed.
- Given the phone has no connection, when the person tries to delete a product or empty the list, then the action is not allowed, because it is only allowed with a connection.

### Edge cases
- Given both people marked the same product as bought without a connection, when both phones are online again, then the product is bought once and no conflict is raised.
- Given one person marked a product as bought and the other unmarked it, when both are online again, then the most recent change wins.

## Out of scope
- Offline use of recipes and the weekly menu (scope is not extended beyond the shopping list).
- The data a product added by hand offline must have, how a product with the same name as an existing one is handled (summed, duplicated or warned), and any limit on products added offline.
- What happens to offline changes (products marked as bought or added) when another person deletes a product or empties the list online, or when the list was regenerated from the weekly menu in the meantime.
- How intermittent or very weak connection in the supermarket is classified (connected or not), what happens when the partners add the same product by hand offline from both phones, and what happens when a person leaves the household with pending changes.
- Showing who marked or added each product after reconnecting, beyond the updated state of the list.
- A maximum time the list can stay offline before it is considered too old, and what the person would see on exceeding it.
- What the person sees and can do if sending the pending changes fails when the connection returns.

## Confirmed decisions
- Any person in the household (the owner and their partner, with the same abilities) can open the shopping list and mark products as bought while the phone has no connection.
- Without a connection, any person in the household can also add products by hand and unmark products. Deleting products and emptying the list are only allowed with a connection.
- Generating or regenerating the list from the weekly menu is not possible without a connection. The user sees a message that indicates a connection is needed.
- The list available without a connection is the last version the phone received while online.
- Success means the household can finish the shopping even if the supermarket has no coverage, and nothing that was marked is lost.
- Changes made without a connection are saved on the phone and sent automatically to the household when the connection returns, without the user doing anything.
- While offline, the user sees a clear notice that they are working without a connection and that there are changes pending to send.
- If both people mark the same product as bought without a connection, it ends up as bought once. This is not treated as a conflict.
- If one person marks a product as bought and the other unmarks it, the most recent change wins when both are online again.
- If the phone has never opened the list while online, the user sees a message that the list is not yet available and that they must connect once first.

## Open questions
- If the person closes the application or restarts the phone before the connection is recovered, what should happen to the changes pending to send and to the list available offline?
