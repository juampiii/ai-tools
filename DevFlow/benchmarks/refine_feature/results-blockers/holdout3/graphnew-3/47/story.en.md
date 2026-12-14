# Keep track of pantry items and their expiry dates

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to record the items in our pantry with their expiry dates and see them ordered by expiry date, so that we throw away less food because we forgot it was there.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. They use the app mostly on a phone, both at home and in the supermarket. Food at home is kept in the kitchen cupboards, the fridge and the freezer.

The work item has only a title. Today there is no way to see what food is at home or when it expires, so food gets forgotten and thrown away. Success is that the household throws away less food because they forgot it was there.

## Business rules
- The owner and their partner have the same permissions. Both can add, view, edit and remove the household's pantry items.
- Each pantry item has a name, a quantity with an optional unit, and an optional expiry date.
- An item cannot be saved without a name.
- An item cannot be saved with a quantity equal to or less than zero.
- When saving is refused, the user sees a message that explains the reason.
- Items without an expiry date are allowed, for example salt or rice. They never appear as expiring soon.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today.
- An item whose expiry date has already passed is shown as expired. It stays in the pantry until someone removes it.
- If the same product is bought twice with different expiry dates, it is stored as two separate items, one per date.
- The list of items is ordered by expiry date.

## Acceptance criteria
### Happy path
- Given a household member is viewing the pantry, when they add an item with a name, a quantity greater than zero and an expiry date, then the item is saved and appears in the pantry list.
- Given the pantry has several items with expiry dates, when a member views the list, then the items are ordered by expiry date.
- Given an item has an expiry date within the next 3 days, including today, when a member views the list, then the item is shown as expiring soon.
- Given an item exists, when either the owner or their partner corrects its data, then the changes are saved and shown in the list.
- Given an item exists, when either the owner or their partner removes it, then it no longer appears in the pantry.

### Errors
- Given a member is adding or editing an item, when they try to save it without a name, then the item is not saved and a message explains that a name is required.
- Given a member is adding or editing an item, when they try to save it with a quantity equal to or less than zero, then the item is not saved and a message explains that the quantity must be greater than zero.

### Edge cases
- Given an item has no expiry date, when a member views the list, then the item is shown and is never marked as expiring soon.
- Given an item's expiry date has passed, when a member views the list, then the item is shown as expired and remains in the pantry until someone removes it.
- Given the same product is added twice with different expiry dates, when a member views the list, then it appears as two separate items, one per date.
- Given an item expires today, when a member views the list, then it is shown as expiring soon.

## Out of scope
- Distinguishing storage locations (kitchen cupboards, fridge, freezer).
- Any link with the rest of the epic, for example making the shopping list generated from the weekly menu (#39) take into account what is already at home.
- Keeping a record of removed items, or distinguishing whether an item was removed because it ran out or because it was thrown away.
- Phone notifications or reminders about expiring food.

## Confirmed decisions
- Both the owner and their partner can add, view, edit and remove the household's pantry items, with the same permissions.
- Each person can add an item with its expiry date, view the list of items ordered by expiry date, correct an item's data and remove it.
- Success is that the household throws away less food because they forgot it was there.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today. Items whose expiry date has passed are shown as expired and stay in the pantry until someone removes them. Phone notifications or reminders about expiring food are out of scope for this story.
- Each pantry item has a name, a quantity with an optional unit, and an optional expiry date. An item cannot be saved without a name or with a quantity equal to or less than zero, and the user sees a message that explains the reason.
- Items without an expiry date are allowed, such as salt or rice, and never appear as expiring soon. If the same product is bought twice with different expiry dates, it is stored as two separate items, one per date.
