# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of the household, I want to open the shopping list and mark products as bought while my phone has no connection, so that the household can finish the shopping even if the supermarket has no signal, and nothing that was marked is lost.

## Context and problem
Work item #47 (type: Issue). The work item has only a title and no description. Supermarkets may have no signal, and the household needs to keep using the shopping list there. Anyone in the household can open the shopping list and mark products as bought while the phone is offline.

## Business rules
- Anyone in the household can open the shopping list and mark products as bought while the phone has no connection.
- The list available offline is the latest version the phone received while online.
- While offline, products can be marked and unmarked as bought.
- While offline, products can be added manually.
- Deleting products and emptying the list are only allowed while online.
- Generating or regenerating the list from the weekly menu is not possible offline. The user sees a message saying a connection is needed.
- If the phone has never opened the list while online, the user sees a message saying the list is not available yet and that they must connect once first.
- Changes made offline are stored on the phone and sent automatically to the household when the connection returns, without the user having to do anything.
- Pending changes are kept on the phone if the app is closed or the phone is restarted while offline, and are sent to the household when the connection returns.
- While offline, the user sees a clear notice that they are working offline and that there are changes pending to be sent.
- If two people mark the same product as bought offline, it ends up bought once and this is not treated as a conflict.
- If one person marks a product as bought and another unmarks it, the most recent change prevails once both are back online.

## Acceptance criteria
### Happy path
- Given the phone has previously opened the shopping list while online and now has no connection, when the user opens the list, then the latest version received while online is shown.
- Given the phone is offline and the list is open, when the user marks a product as bought, then the product shows as bought and the change is stored on the phone as pending.
- Given the phone is offline, when the user unmarks a product previously marked as bought, then the product shows as not bought and the change is stored as pending.
- Given the phone is offline, when the user adds a product manually, then the product appears in the list and the change is stored as pending.
- Given the phone is offline, when the user looks at the list, then a clear notice shows that they are working offline and that there are changes pending to be sent.
- Given the phone has pending changes and the connection returns, when the phone is back online, then the changes are sent automatically to the household without any action from the user.

### Errors
- Given the phone is offline, when the user tries to generate or regenerate the list from the weekly menu, then a message says a connection is needed and the list is not generated.
- Given the phone has never opened the shopping list while online, when the user tries to open it offline, then a message says the list is not available yet and that they must connect once first.

### Edge cases
- Given two people mark the same product as bought while offline, when both are back online, then the product is bought once and no conflict is shown.
- Given one person marks a product as bought and another unmarks it, when both are back online, then the most recent change prevails.
- Given the phone has pending changes, when the app is closed or the phone is restarted while offline, then the pending changes are kept and sent to the household when the connection returns.

## Out of scope
- Changing the weekly menu or the recipes while offline.
- What the user sees, and what is done with the changes, when some changes cannot be sent after the connection returns (for example, because the product no longer exists).
- How long the list stays available offline, and any time limit or limit on the number of pending changes that can accumulate offline.
- Whether a person who leaves the household keeps the list stored on their phone, can still view it, or can send pending changes.
- The message shown when the user tries to delete products or empty the list while offline.

## Confirmed decisions
- Anyone in the household can open the shopping list and mark products as bought while the phone has no connection.
- The list available offline is the latest version the phone received while online.
- Adding products manually is allowed offline. Deleting products and emptying the list are only allowed online.
- Generating or regenerating the list from the weekly menu is not possible offline. The user sees a message saying a connection is needed.
- Changing the weekly menu or the recipes offline is out of scope for this story.
- The benefit is that the household can finish the shopping even if the supermarket has no signal, and nothing that was marked is lost.
- Changes made offline are stored on the phone and sent automatically to the household when the connection returns, without the user having to do anything.
- While offline, the user sees a clear notice that they are working offline and that there are changes pending to be sent.
- If the phone has never opened the list while online, the user sees a message saying the list is not available yet and that they must connect once first.
- If two people mark the same product as bought offline, it ends up bought once and this is not treated as a conflict.
- If one person marks a product as bought and another unmarks it, the most recent change prevails once both are back online.
- Products can be marked and unmarked as bought offline (the most recent change prevails).
- Pending changes are kept on the phone if the app is closed or the phone is restarted while offline, and are sent to the household when the connection returns.
