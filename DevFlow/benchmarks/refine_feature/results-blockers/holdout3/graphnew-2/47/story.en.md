# Keep track of pantry items and their expiry dates

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a two-person household (the owner or their partner), I want to keep track of the pantry items we have at home and their expiry dates, so that we throw away less food because we forgot it was there.

## Context and problem
The owner and their partner share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is used mostly on a phone, both at home and in the supermarket. Food at home is kept in the kitchen cupboards, the fridge and the freezer. Today there is no way to record what food is at home or when it expires, so food gets forgotten and thrown away. Success is that the household throws away less food because they forgot it was there.

## Business rules
- The pantry is shared by the whole household. Both people have the same permissions: either can view, add, edit and remove items, and both see the same pantry.
- Each pantry item has a name, a quantity with an optional unit, and an optional expiry date.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today.
- An item whose expiry date has already passed is shown as expired. It stays in the pantry until someone removes it.
- The pantry list can be sorted by expiry date, with the soonest dates first and items without a date at the end.

## Acceptance criteria
### Happy path
- Given a person in the household, when they add an item with a name and a quantity, and optionally a unit and an expiry date, then the item appears in the shared pantry.
- Given an item in the pantry, when either person edits it, then both people see the updated item.
- Given an item in the pantry, when either person removes it, then it no longer appears for either person.
- Given a pantry with items, when a person sorts the list by expiry date, then the items with the soonest dates appear first and the items without a date appear at the end.
- Given an item whose expiry date is within the next 3 days, including today, when a person views the pantry, then the item is shown as expiring soon.

### Edge cases
- Given an item whose expiry date is today, when a person views the pantry, then the item is shown as expiring soon.
- Given an item whose expiry date has already passed, when a person views the pantry, then the item is shown as expired and stays in the pantry until someone removes it.
- Given an item without an expiry date, when the list is sorted by expiry date, then the item appears after all items that have a date.

## Out of scope
- Phone notifications or reminders about expiring food.
- Removing pantry items automatically after cooking a recipe.
- Subtracting the pantry from the shopping list.

## Confirmed decisions
- The owner and their partner share the same household and have the same permissions: both can view, add, edit and remove pantry items.
- The pantry is shared by the whole household; either person can add, edit or remove items, and both see the same pantry.
- Each pantry item has a name, a quantity with an optional unit, and an optional expiry date.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today.
- Items whose expiry date has already passed are shown as expired, and they stay in the pantry until someone removes them.
- The pantry list can be sorted by expiry date, with the soonest dates first and items without a date at the end.
- Success is: the household throws away less food because they forgot it was there.
- Out of scope for this story: phone notifications or reminders about expiring food; removing pantry items automatically after cooking a recipe; subtracting the pantry from the shopping list.

## Open questions
These questions do not block the work.
- Can the same product (same name) appear more than once in the pantry, or should there be only one? Is a quantity of zero or with decimals allowed?
- When someone removes a product, does it disappear permanently or should it be recoverable? What happens to the pantry if the household's composition changes?
- What should the person see if they try to save a product without a name, or with an invalid quantity or date?
- What should happen if a product is added with an expiry date that has already passed, or if the quantity reaches zero: does it stay in the list or is it removed?
