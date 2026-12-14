# Keep track of pantry items and their expiry dates

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to keep a shared pantry of items with their quantities and expiry dates, so that we throw away less food because we forgot it was there.

## Context and problem
Work item #47 belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is used mostly on a phone, both at home and in the supermarket.

Food at home is kept in the kitchen cupboards, the fridge and the freezer. Right now there is no way to record what food the household has or when it expires. Food gets forgotten and then thrown away.

This story covers recording and viewing pantry items, with expiry dates visible in the list. It sends no reminders.

Success is that the household throws away less food because they forgot it was there.

## Business rules
- The pantry is shared by the whole household. The owner and their partner see and modify the same pantry, with the same permissions.
- Either person can add, edit or remove items.
- Each pantry item has a name, a quantity, an optional unit and an optional expiry date.
- The name and the quantity are mandatory. The unit and the expiry date are optional.
- An item cannot be saved without a name.
- An item cannot be saved with a quantity of zero or less. The user sees a message explaining the reason.
- If the same product is bought twice with different expiry dates, it is stored as two separate items, one per date.
- An expiry date in the past can be entered. The item is shown as expired immediately.
- An item expires soon when its expiry date is within the next 3 days, including today.
- Items whose expiry date has passed are shown as expired. They stay in the pantry until someone removes them.
- To consume part of an item, the quantity is edited. It must stay greater than zero.
- When an item is used up, it is removed from the pantry.
- The pantry list can be sorted by expiry date, with the nearest dates first and items without a date at the end.

## Acceptance criteria
### Happy path
- Given a household with a shared pantry, when the owner adds an item with a name and a quantity, then the item appears in the pantry for both the owner and their partner.
- Given an item in the pantry, when either person edits its name, quantity, unit or expiry date, then both people see the updated item.
- Given an item in the pantry, when either person removes it, then it no longer appears for either person.
- Given an item with the optional unit and expiry date left empty, when it is saved, then it is stored with only its name and quantity.
- Given an item whose expiry date is today or within the next 3 days, when the pantry is viewed, then the item is shown as expiring soon.
- Given an item whose expiry date has passed, when the pantry is viewed, then the item is shown as expired and remains in the pantry.
- Given pantry items with different expiry dates and some without a date, when the list is sorted by expiry date, then the nearest dates come first and items without a date come last.
- Given an item with a quantity greater than zero, when someone consumes part of it and edits the quantity to a lower value above zero, then the item stays with the new quantity.
- Given an item that has been used up, when someone removes it, then it disappears from the pantry.

### Errors
- Given the form to add or edit an item, when the user tries to save it without a name, then it is not saved and the user sees a message explaining why.
- Given the form to add or edit an item, when the user tries to save it with a quantity of zero or less, then it is not saved and the user sees a message explaining why.
- Given the form to add or edit an item, when the user tries to save it without a quantity, then it is not saved and the user sees a message explaining why.

### Edge cases
- Given the same product bought twice with different expiry dates, when both are added, then they are stored and shown as two separate items, one per date.
- Given the form to add an item, when the user enters an expiry date in the past, then the item is saved and shown as expired immediately.
- Given an item with no expiry date, when the pantry is sorted by expiry date, then it is shown after all items that have a date.
- Given an item whose expiry date is today, when the pantry is viewed, then it is shown as expiring soon and not as expired.
- Given an item that is already expired, when its date has passed, then it is not removed automatically and stays until someone removes it.

## Out of scope
- Phone notifications or reminders about expiring food.
- Removing pantry items automatically after cooking a recipe.
- Subtracting the pantry from the shopping list.
- Recording where each item is stored (cupboard, fridge or freezer), and viewing the pantry by that location.
- Defining what happens to the pantry and its items if the partner leaves the household or the shared household is dissolved.
- Defining whether quantities can be decimal (for example 0.5 kg) or only whole numbers.
- Defining whether two items with the same name and the same expiry date (or both without a date) are kept separate or grouped by adding their quantities.
- Defining what happens when both members modify the same item at the same time, or when one removes it while the other is editing it.
- Searching or filtering the pantry by name.

## Confirmed decisions
- The owner and their partner see and modify the same household pantry, with the same permissions.
- The pantry is shared by the whole household. Either person can add, edit or remove items, and both see the same pantry.
- Each pantry item has a name, a quantity with an optional unit and an optional expiry date.
- Success is that the household throws away less food because they forgot it was there.
- Phone notifications or reminders about expiring food are out of scope for this story.
- Removing pantry items automatically after cooking a recipe is out of scope.
- Subtracting the pantry from the shopping list is out of scope.
- An item expires soon when its expiry date is within the next 3 days, including today.
- Items with a past date are shown as expired.
- The pantry list can be sorted by expiry date, with the nearest dates first and items without a date at the end.
- If the same product is bought twice with different expiry dates, it is stored as two separate items, one per date.
- An item cannot be saved without a name or with a quantity of zero or less. The user sees a message explaining the reason.
- A past expiry date can be entered, and the item is shown as expired immediately.
- Items whose expiry date has passed are shown as expired and stay in the pantry until someone removes them.
- The name and the quantity are mandatory. The unit and the expiry date are optional.
- To consume part of an item, its quantity is edited and must stay greater than zero. When the item is used up, it is removed from the pantry.
