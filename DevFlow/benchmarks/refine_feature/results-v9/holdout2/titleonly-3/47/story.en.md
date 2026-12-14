# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a household, I want to open the shopping list and mark products as purchased on my phone without a network connection, so that I can do my shopping in the supermarket with my list available even without coverage or connection.

## Context and problem
People in a household do their shopping in supermarkets that may have no signal. Success means the household can finish the shopping even when the supermarket has no signal, and no product marked as purchased is lost.

## Business rules
- Any person in the household can open the shopping list and mark products as purchased without a network connection on their phone.
- The list available offline is the last version the phone received while online.
- Adding products by hand is allowed offline.
- Deleting products and emptying the list are allowed only with a connection.
- Generating or regenerating the list from the weekly menu is not possible offline.
- Changes made offline are saved on the phone. They are sent to the household automatically when the connection returns, without the user having to do anything.
- If two people mark the same product as purchased offline, it ends up purchased only once. This is not treated as a conflict.
- If one person marks a product as purchased and another unmarks it, the most recent change wins when both have regained the connection.

## Acceptance criteria
### Happy path
- Given a phone that has opened the list while online, when a household member opens the list without a connection, then the last version the phone received while online is shown.
- Given the list is open offline, when a household member marks a product as purchased, then the product shows as purchased and the change is saved on the phone.
- Given the list is open offline, when a household member adds a product by hand, then the product is added to the list and saved on the phone.
- Given changes were made offline on the phone, when the connection returns, then the changes are sent to the household automatically, without the user doing anything.

### Errors
- Given the phone has no connection, when a household member tries to generate or regenerate the list from the weekly menu, then a message says that a connection is needed.
- Given the phone has never opened the list while online, when a household member tries to open the list offline, then a message says the list is not available yet and that they must connect once first.
- Given the phone has no connection, when a household member tries to delete a product or empty the list, then the action is not allowed, because both require a connection.

### Edge cases
- Given two household members each mark the same product as purchased offline, when both regain the connection, then the product is purchased only once and no conflict is raised.
- Given one household member marks a product as purchased offline and another unmarks it, when both regain the connection, then the most recent change is the one that remains.

## Out of scope
- Changing the weekly menu or the recipes offline.
- Limits on offline use, such as a maximum time during which the last downloaded version of the list can be used, or a maximum number of products added by hand offline.
- What happens to the changes a person made offline when the list changed in the meantime (another person empties it, regenerates it or deletes a product, or the person leaves the household) and the connection returns.
- What the person sees if, when the connection returns, the saved changes cannot be sent to the household.
- Whether a product appears once or duplicated when two household members add the same product by hand offline, or when someone adds offline a product that already exists in the list.

## Confirmed decisions
- Who uses the shopping list and in what role? -> Any person in the household can open the shopping list and mark products as purchased without a network connection on the phone.
- What must the person be able to do offline in the supermarket? -> Any person in the household can open the list and mark products as purchased offline. The list available offline is the last version the phone received while online. Adding products by hand is allowed offline, but deleting products and emptying the list are only allowed with a connection. Changes made offline are saved on the phone and sent to the household automatically when the connection returns, without the user having to do anything.
- What benefit does the user seek from this capability? -> The person can do their shopping in the supermarket with their list available even without coverage or connection.
- How will users and the business know the feature meets its goal? -> Success is that the household can finish the shopping even if the supermarket has no signal, and that no product marked as purchased is lost.
- What is the scope? -> Generating or regenerating the list from the weekly menu is not possible offline; the user sees a message saying a connection is needed. Adding products by hand is allowed offline, but deleting products and emptying the list only with a connection. If the phone has never opened the list while online, the user sees a message saying the list is not available yet and that they must connect once first. Changing the weekly menu or the recipes offline is out of scope for this story.
- If two household members modify the same list offline, what should the result be? -> If two people mark the same product as purchased offline, it ends up purchased only once and is not treated as a conflict. If one person marks a product as purchased and another unmarks it, the most recent change wins when both regain the connection.
