# Keep track of pantry items and their expiry dates

**Work item:** #47 (no link available; tracker not accessible in this run)
**Status:** Ready for technical planning

## User story

As a member of the household, I want to keep track of the food items we have at home and their expiry dates, so that we know what food is at home and what is about to expire, and can use it in time instead of wasting it.

## Context and problem

- From the epic #33 "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is used mostly on a phone, at home and in the supermarket. Food at home is kept in the kitchen cupboards, the fridge and the freezer.
- From work item #47: only the title is available; there is no description or acceptance criteria.
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book".

## Business rules

- The pantry is shared by the whole household: both people see the same pantry.
- Either person can add, edit or remove pantry items.
- Each pantry item has a name, a quantity with an optional unit, and an optional expiry date. The place where it is kept (cupboard, fridge, freezer) is not recorded.
- Name and quantity are required, and the quantity must be greater than zero.
- The pantry is shown ordered by expiry date. Items without an expiry date are listed after all items that have one, with no mark.
- An item whose expiry date has passed is shown as expired and stays in the pantry until someone removes it.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today: from today up to and including 3 days from today (for example, on the 10th, items dated the 10th to the 13th).
- An expiry date in the past can be entered; the item is shown as expired right away.
- If the same product is bought twice with different expiry dates, it is kept as two separate items, one per date.
- There are no notifications or reminders.

## Acceptance criteria

### Happy path

- Given a household with an empty pantry, when one person adds an item with a name, a quantity and an expiry date, then the item appears in the pantry.
- Given an item added by one person, when the other person opens the pantry, then they see the same item.
- Given an existing item, when either person edits its name, quantity, unit or expiry date, then both see the updated item.
- Given an existing item, when either person removes it, then it no longer appears in the pantry for either of them.
- Given items with different expiry dates, when the pantry is shown, then they are ordered by expiry date.
- Given today is the 10th and an item expires on the 10th, 11th, 12th or 13th, when the pantry is shown, then it is marked as expiring soon.
- Given today is the 10th and an item expires on the 14th or later, when the pantry is shown, then it carries no mark.
- Given an item whose expiry date has passed, when the pantry is shown, then it is marked as expired and remains listed until someone removes it.

### Errors

- Given an item without a name, or without a quantity, or with a quantity of zero or less, when the person tries to save it, then it is not saved and the person is told what to fix.

### Edge cases

- Given items with and without an expiry date, when the pantry is shown, then those without a date come after all those with a date and carry no mark.
- Given a person enters an expiry date in the past, when they save the item, then it is saved and shown as expired right away.
- Given the same product with two different expiry dates, when both are added, then the pantry shows two separate items, one per date.

## Out of scope

- Phone notifications or reminders about food that is expiring.
- Removing pantry items automatically after cooking a recipe.
- Subtracting the pantry from the shopping list.
- Recording where an item is kept (cupboard, fridge or freezer).
- Adding items to the pantry automatically after shopping.
- Suggesting recipes from what is in the pantry.
- Barcode scanning.
- Any special handling of the same product added twice with the same expiry date (detecting or merging it).

## Confirmed decisions

- Benefit: know what food is at home and what is about to expire, to use it in time and avoid waste.
- The whole household shares one pantry; either person can add, edit and remove items.
- Item data: name, quantity with an optional unit, optional expiry date; no storage place.
- Ordering by expiry date, marks for expired and expiring soon, no notifications; items without date go last, unmarked.
- "Expiring soon" is within the next 3 days, including today (today through 3 days from today).
- Name and quantity required, quantity greater than zero.
- Past dates can be entered; the item shows as expired at once. Expired items stay until removed.
- Same product with different expiry dates: separate items. Same product with the same date: out of scope for now.
- Exclusions: all the ones listed in "Out of scope".

## Pending proposals

None.

## Open questions

None.

## Dependencies

None identified. The sibling items #39 and #40 are not affected, since the pantry is not connected to the shopping list in this story.
