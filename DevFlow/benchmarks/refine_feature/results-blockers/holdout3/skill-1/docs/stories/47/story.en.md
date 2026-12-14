# Keep track of pantry items and their expiry dates

**Work item:** #47 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of a household that shares meal planning and shopping, I want to keep track of the food we have at home and when it expires, so that the household throws away less food because they forgot it was there.

## Context and problem

- From the work item #47: only the title is available ("Keep track of pantry items and their expiry dates"); there is no description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The app is used mostly on a phone, both at home and in the supermarket.
  - Food at home is kept in the kitchen cupboards, the fridge and the freezer.
- Sibling items (titles only): #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book".
- Problem (confirmed by the user): food gets thrown away because the household forgot it was there.

## Business rules

- The pantry is shared by the whole household. Either person can add, edit or remove items, and both see the same pantry.
- Each pantry item has a name, a quantity with an optional unit, and an optional expiry date.
- An item cannot be saved without a name, or with a quantity of zero or less. The user sees a message explaining why.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today (exact day count: see open question 1).
- Items without an expiry date, such as salt or rice, are allowed and never show up as expiring.
- Items whose expiry date has already passed are shown as expired. They stay in the pantry until someone removes them.
- The pantry list can be sorted by expiry date, with the soonest dates first and items without a date at the end.
- If the same product is bought twice with different expiry dates, it is kept as two separate items, one per date.
- An expiry date in the past can be entered, and the item is shown as expired right away.

## Acceptance criteria

Provisional until the open questions are answered.

### Happy path

- Given two people in the same household, when one of them adds, edits or removes a pantry item, then the other one sees the change in the same pantry.
- Given a new item, when it is added with a name, a quantity greater than zero and an expiry date, then it appears in the pantry with those data. The unit may be left empty.
- Given items with different expiry dates and one without a date, when the list is sorted by expiry date, then the soonest dates come first and the item without a date comes last.
- Given an item whose expiry date is within the next 3 days, including today, when the pantry is shown, then it is marked as expiring soon.

### Errors

- Given a pantry item being saved without a name, when the user saves it, then it is not saved and the user sees a message explaining that the name is needed.
- Given a pantry item being saved with a quantity of zero or less, when the user saves it, then it is not saved and the user sees a message explaining that the quantity must be greater than zero.

### Edge cases

- Given an item without an expiry date, when the pantry is shown, then it is never marked as expiring or expired.
- Given an item whose expiry date has passed, when the pantry is shown, then it is marked as expired and stays in the pantry until someone removes it.
- Given a past expiry date entered for a new item, when it is saved, then the item is accepted and shown as expired right away.
- Given the same product bought twice with different expiry dates, when both are added, then they are two separate items, one per date.

## Out of scope

- Phone notifications or reminders about expiring food.
- Removing pantry items automatically after cooking a recipe.
- Subtracting the pantry from the shopping list.
- Using the pantry when planning the menu, and scanning barcodes or receipts (read from the reply "4. Out of scope for now" to proposal 4 of round 2).
- Recording where an item is kept (cupboards, fridge or freezer), and filtering or grouping the pantry by it, for now.

## Confirmed decisions

- Benefit: the household throws away less food because they forgot it was there.
- The pantry is one shared pantry per household; either person can add, edit or remove items.
- Item data: name, quantity with an optional unit, optional expiry date.
- Name is required and the quantity must be greater than zero; otherwise the item is not saved and the user sees an explanatory message.
- Expiring soon means the expiry date is within the next 3 days, including today. The threshold is the same for every item.
- Items without a date are allowed and never expire. Expired items stay until removed.
- Sorting by expiry date: soonest first, items without a date last.
- One item per expiry date for the same product.
- Past expiry dates can be entered.
- Out of scope: notifications and reminders, automatic removal after cooking, subtracting the pantry from the shopping list, using the pantry in menu planning, barcode and receipt scanning, and the location of an item (cupboards, fridge, freezer) for now.

## Pending proposals

None. The user stopped the refinement; the proposals that were not confirmed are kept below as open questions with the proposal that was offered, which is not a requirement.

## Open questions

All three block closing the story, because they change the acceptable result and the rules. The story stays as "Needs refinement" until they are answered.

1. **Counting the days for "expiring soon":** which reading is meant? **A.** From today up to and including the date 3 days from today (on the 14th: the 14th, 15th, 16th and 17th). **B.** Today and the 2 following days (the 14th, 15th and 16th). The replies repeated the rule without choosing.
2. **Quantity:** is the quantity required, and may it have decimals (for example, 0.5 kg)? Proposal offered: yes to both.
3. **Removing an item:** does removing delete it from the pantry with no history kept? Proposal offered: yes.

## Dependencies

None known. The exclusions keep this story independent of #39 and #40.
