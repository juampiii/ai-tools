# Keep track of pantry items and their expiry dates

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a shared household, I want to keep track of the pantry items we have at home and their expiry dates, so that we throw away less food because we forgot it was there.

## Context and problem
Work item #47 belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They mostly use the app on a phone. Today there is no way to record which items are in the pantry or when they expire, so food gets forgotten and thrown away. The pantry is shared by the whole household, and both people see the same pantry.

## Business rules
- Both people in the household can view and modify the pantry, with the same permissions.
- Either person can add, edit or remove items.
- Each pantry item has a name, a quantity, an optional unit and an optional expiry date.
- The name and the quantity are required. The unit and the expiry date are optional.
- An item cannot be saved without a name or with a quantity of zero or less. The app shows a message that explains the reason.
- If the same product is bought twice with different expiry dates, it is stored as two separate items, one per date.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today.
- Items whose expiry date has already passed are shown as expired. They stay in the pantry until someone removes them.
- An expiry date that has already passed can be entered.
- The pantry list can be sorted by expiry date, with the soonest dates first and items without a date at the end.

## Acceptance criteria
### Happy path
- Given a person in the household, when they add an item with a name and a quantity, then the item is saved in the shared pantry.
- Given a person in the household, when they add an item with a unit and an expiry date, then the item is saved with that unit and date.
- Given an item in the pantry, when either person edits or removes it, then the change is saved and both people see the same pantry.
- Given items with different expiry dates and some without a date, when the person sorts the pantry by expiry date, then the soonest dates appear first and items without a date appear at the end.
- Given an item whose expiry date is today or within the next 3 days, when the person views the pantry, then the item is shown as expiring soon.

### Errors
- Given the person leaves the name empty, when they try to save the item, then it is not saved and a message explains that the name is required.
- Given the person enters a quantity of zero or less, when they try to save the item, then it is not saved and a message explains that the quantity must be greater than zero.

### Edge cases
- Given an item already exists for a product, when the person adds the same product with a different expiry date, then it is stored as a separate item.
- Given the person enters an expiry date that has already passed, when they save the item, then the item is saved and shown as expired immediately.
- Given an item whose expiry date has passed, when the person views the pantry, then the item is shown as expired and remains in the pantry until someone removes it.
- Given an item without an expiry date, when the person views the pantry, then the item is shown without a date, and it is not shown as expiring soon or expired.

## Out of scope
- Which storage places the pantry covers (kitchen cupboards, fridge, freezer), and distinguishing where each item is kept.
- Any link between the pantry and the shopping list or the weekly menu, such as not buying what is already at home or adding finished items to the list.
- How an item is handled when it is partly consumed or used up, whether it disappears at zero or must be removed explicitly, and whether a deletion can be undone.
- What happens to the pantry items when one of the two people leaves the household or the app.
- What happens when two people modify the same item at the same time.
- How items with the same expiry date are ordered, and what is shown when the pantry is empty.
- Whether decimal quantities (for example 0.5 kg or 1.5 litres) are supported or only whole numbers.
- A maximum number of items in the pantry, and what is shown when it is reached.

## Confirmed decisions
- Both people in the household can view and modify the pantry with the same permissions.
- The pantry is shared by the whole household. Either person can add, edit or remove items, and both see the same pantry.
- Each pantry item has a name, a quantity with an optional unit and an optional expiry date.
- The pantry list can be sorted by expiry date, with the soonest dates first and items without a date at the end.
- Success is: the household throws away less food because they forgot it was there.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today.
- Items whose expiry date has already passed are shown as expired, and they stay in the pantry until someone removes them.
- Phone notifications or reminders about expiring food are out of scope for this story.
- If the same product is bought twice with different expiry dates, it is saved as two separate items, one per date.
- An item cannot be saved without a name or with a quantity of zero or less, and a message explaining the reason is shown.
- The name and the quantity are required. The unit and the expiry date are optional.
- An expiry date that has already passed can be entered, and the item is shown as expired immediately.
