# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a household member, I want to open the shopping list and mark products as bought while my phone has no connection, so that the household can finish the shopping even if the supermarket has no signal and nothing that was marked is lost.

## Context and problem
The work item (#47, type: Issue) has only a title and no description. Supermarkets often have no signal. Without a connection, the household needs to keep using the shopping list and must not lose what was marked while offline.

## Business rules
- Any person in the household can open the shopping list and mark products as bought while the phone has no connection.
- Without a connection, the latest version of the list that the phone received while online is available.
- Without a connection, products can be added manually.
- Removing products and emptying the list are only possible with a connection.
- Generating or regenerating the list from the weekly menu is not possible without a connection.
- Changes made offline are stored on the phone. They are sent automatically to the household when the connection returns, without the user doing anything.
- If two people mark the same product as bought offline, it ends up bought once. This is not treated as a conflict.
- If one person marks a product as bought and another unmarks it, the most recent change prevails once both have a connection again.

## Acceptance criteria
### Happy path
- Given the phone has previously received the list while online and now has no connection, when a household member opens the shopping list, then the latest version received online is shown.
- Given the list is open and the phone has no connection, when a household member marks a product as bought, then the product shows as bought and the change is kept on the phone.
- Given the phone has no connection, when a household member adds a product manually, then the product is added to the list on the phone.
- Given changes were made offline on the phone, when the connection returns, then the changes are sent automatically to the household without any user action and nothing that was marked is lost.

### Errors
- Given the phone has never opened the list with a connection, when a household member tries to open it without a connection, then a message says the list is not available yet and that they must connect once first.
- Given the phone has no connection, when a household member tries to generate or regenerate the list from the weekly menu, then a message says a connection is needed.

### Edge cases
- Given two people mark the same product as bought while offline, when both phones regain connection, then the product is bought once and no conflict is raised.
- Given one person marks a product as bought and another unmarks it while offline, when both have a connection again, then the most recent change prevails.

## Out of scope
- Changing the weekly menu or the recipes without a connection.
- Any limit on offline use, such as the maximum time the phone can stay offline or the maximum number of products that can be added manually.
- Defining what happens when a product that is already in the list is added manually offline (whether it adds to the existing quantity, creates a separate line or warns the person).
- Defining what happens on reconnection to what was marked or added manually offline, when another household member, while online, removed that product or emptied or regenerated the list in the meantime (whether it is kept, discarded or the person is warned).

## Confirmed decisions
- Who uses the list offline and in what role: any person in the household can open the shopping list and mark products as bought while the phone has no connection.
- What the user can do offline: any person in the household can open the list and mark products as bought. Products can be added manually offline, but products cannot be removed and the list cannot be emptied (only with a connection). Generating or regenerating the list from the weekly menu is not possible offline, and a message says a connection is needed. Changing the weekly menu or the recipes offline is out of scope for this story.
- Benefit sought: the household can finish the shopping even if the supermarket has no signal, and nothing that was marked is lost.
- How correct operation is recognized: the household can finish the shopping even if the supermarket has no signal, and nothing that was marked is lost.
- Scope of availability: offline, the latest version of the list that the phone received while online is available. If the phone has never opened the list with a connection, a message says the list is not available yet and that the user must connect once first. Generating or regenerating the list from the weekly menu is not possible offline (a message says a connection is needed). Changing the weekly menu or the recipes offline is out of scope for this story.
- Conflicts when the connection returns: if two people mark the same product as bought offline, it ends up bought once and is not treated as a conflict. If one person marks a product as bought and another unmarks it, the most recent change prevails when both have a connection again. Changes made offline are stored on the phone and sent automatically to the household when the connection returns, without the user doing anything.
