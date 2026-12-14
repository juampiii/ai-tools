# Keep track of pantry items and their expiry dates

**Work item:** #47 (no link available)
**Status:** Ready for technical planning

## User story

As a member of a shared household, I want to keep track of the food items we have at home and their expiry dates, so that the household throws away less food because they forgot it was there.

## Context and problem

- From the work item #47: only the title is available ("Keep track of pantry items and their expiry dates"); there is no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is used mostly on a phone, at home and in the supermarket. Food at home is kept in the kitchen cupboards, the fridge and the freezer.
- Sibling items (titles only): #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book".
- Expected result, as defined by the user: the household can see what it has and when it expires, so that food is not forgotten and thrown away.

## Business rules

- The pantry is shared by the whole household. Both people see the same pantry, and either of them can add, edit or remove items.
- Each pantry item has a name, a quantity with an optional unit, and an optional expiry date.
- The name is required and the quantity must be a number greater than zero. If either is missing or invalid, the item is not saved and the person is told what to fix.
- The same food can be added more than once (for example two packs with different expiry dates). Each entry is kept separately.
- Items without an expiry date (for example salt or rice) are allowed and never show up as expiring or expired.
- The pantry can be viewed ordered by closest expiry date.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today: that is, today, tomorrow, in 2 days or in 3 days. An item that expires today is expiring, not expired.
- An item whose expiry date has already passed is shown as expired. It stays in the pantry until someone removes it.
- Items that are expiring soon or expired are clearly marked.

## Acceptance criteria

### Happy path

- Given a household with a pantry, when either person adds an item with a name and a quantity (and optionally a unit and an expiry date), then the item appears in the pantry for both people.
- Given an item in the pantry, when either person edits it, then both see the updated item.
- Given an item in the pantry, when either person removes it, then it disappears for both.
- Given items with different expiry dates, when the pantry is viewed ordered by expiry, then the item with the closest expiry date comes first.
- Given an item whose expiry date is today or within the next 3 days, when the pantry is viewed, then the item is clearly marked as expiring soon.

### Errors

- Given a new or edited item without a name, when the person tries to save it, then it is not saved and the person is told that the name is required.
- Given a new or edited item whose quantity is missing, zero, negative or not a number, when the person tries to save it, then it is not saved and the person is told that the quantity must be a number greater than zero.

### Edge cases

- Given an item without an expiry date, when the pantry is viewed, then it is never marked as expiring or expired.
- Given an item that expires today, when the pantry is viewed, then it is marked as expiring soon and not as expired.
- Given an item that expires in 4 days or more, when the pantry is viewed, then it is not marked.
- Given an item whose expiry date has passed, when the pantry is viewed, then it is shown as expired and it stays in the pantry until someone removes it.
- Given two entries of the same food with different expiry dates, when the pantry is viewed, then both are shown as separate items, each with its own date.

## Out of scope

- Phone notifications or reminders about expiring food.
- Removing pantry items automatically after cooking a recipe.
- Subtracting the pantry from the shopping list.
- Recording where each item is kept (cupboard, fridge or freezer), for now.

## Confirmed decisions

- Both members of the household share one pantry and have the same permissions.
- Item data is name, quantity with optional unit, and optional expiry date; items without an expiry date are allowed.
- The pantry can be ordered by closest expiry; expired items and items expiring soon are clearly marked.
- Expired items stay until someone removes them.
- Out of scope: notifications, automatic removal after cooking, subtracting the pantry from the shopping list, and the location of each item (for now).
- An item that expires today is expiring soon, not expired.
- The name is required and the quantity must be greater than zero.
- Repeated foods are kept as separate entries.
- Benefit and measure of success: the household throws away less food because they forgot it was there.
- "Expiring soon" means the expiry date is within the next 3 days, including today (stated by the user twice; read as today plus the next 3 days).

## Pending proposals

None.

## Open questions

None.

## Dependencies

None. The links with #39 and #40 (subtracting the pantry from the shopping list) are out of scope.
