# Use the shopping list in the supermarket without a network connection

**Work item:** #47
**Status:** Needs refinement

## User story
As a member of a household (the owner or their partner), I want to use the shared shopping list on my phone when there is no network connection, so that the household can finish their shopping even when the supermarket has no signal and nothing marked is lost.

## Context and problem
Two people (the owner and their partner) share one household and keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket, where there may be no signal. Without a connection, the household needs to keep using the list to finish their shopping.

## Business rules
- Either person in the household can open the shopping list and mark items as bought while the phone has no network connection, with the same permissions.
- The list available without connection is the last version the phone received while it was online.
- Adding items by hand is allowed without connection.
- Deleting items and clearing the list are only allowed with connection.
- Generating or regenerating the list from the weekly menu is not possible without connection.
- Changes made without connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything.

## Acceptance criteria
### Happy path
- Given the phone has no network connection, when either member of the household opens the shopping list, then they see the last version the phone received while it was online.
- Given the phone has no network connection, when either member marks an item as bought, then the item shows as bought on that phone.
- Given the phone has no network connection, when either member adds an item by hand, then the item appears in the list on that phone.
- Given changes were made without connection, when the connection comes back, then the changes are sent to the household automatically, without the user doing anything, and nothing marked is lost.

### Errors
- Given the phone has no network connection, when the user tries to generate or regenerate the list from the weekly menu, then the list is not generated and the user sees a message saying it needs a connection.

## Out of scope
- Any limit on the time spent without connection, on the number of changes made without connection, or on the number of items added by hand without connection.
- The handling of an item added by hand that repeats one already in the list.

## Open questions
- ¿Qué debe ver el usuario sin conexión cuando intenta borrar un producto o vaciar la lista (que solo se permiten con conexión), y qué debe ver si los cambios hechos sin conexión no se pueden enviar al volver la conexión?
- Si los dos miembros del hogar cambian la misma lista mientras uno está sin conexión (por ejemplo, uno marca como comprado un producto que el otro borra o regenera la lista con conexión, o ambos marcan/desmarcan el mismo producto), ¿qué debe prevalecer al reconectar y qué debe ver cada uno?

## Confirmed decisions
- Either person in the household can open the shopping list and mark items as bought while the phone has no network connection.
- The list available without connection is the last version the phone received while it was online.
- Adding items by hand is allowed offline, but deleting items and clearing the list are only allowed with connection.
- Generating or regenerating the list from the weekly menu is not possible without connection; the user sees a message saying it needs a connection.
- Changing the weekly menu or the recipes without connection is out of scope for this story.
- Success is: the household can finish their shopping even when the supermarket has no signal, and nothing marked is lost.
- Changes made without connection are kept on the phone and sent to the household automatically when the connection comes back, without the user doing anything.
