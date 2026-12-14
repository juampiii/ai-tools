# Keep track of pantry items and their expiry dates

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to register pantry products with their expiry date and view the list of products with their dates, so that our household throws away less food because we forgot we had it.

## Context and problem
Work item #47 belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. The app is used mostly on a phone, both at home and in the supermarket. Food at home is kept in the kitchen cupboards, the fridge and the freezer.

Problem: the household has no way to keep track of the products it has at home and when they expire. Food gets thrown away because people forget they had it. The success measure is that the household throws away less food for this reason.

## Business rules
- The pantry is shared by the whole household. The owner and their partner both see the same pantry.
- Both people have the same permissions. Either can view, add, edit and remove products.
- Each product has a name, a quantity with an optional unit, and an optional expiry date.
- A product cannot be saved without a name.
- A product cannot be saved with a quantity equal to or less than zero.
- When a product cannot be saved for either reason, the user sees a message explaining why.
- If the same product is bought twice with different expiry dates, it is stored as two separate products, one per date.
- A product with an expiry date in the past is accepted and shown as expired immediately.
- Expired products stay in the pantry until someone removes them.
- Products without an expiry date (such as salt or rice) are allowed. They never appear as close to expiring.

## Acceptance criteria
### Happy path
- Given a household member is adding a product, when they enter a name, a quantity with a unit and an expiry date and save, then the product is saved and appears in the pantry list with its expiry date.
- Given the pantry contains products, when either member opens the pantry, then they see the list of products with their expiry dates, and both members see the same list.
- Given a product is in the pantry, when either member edits it, then the changes are saved and shown in the pantry.
- Given a product is in the pantry, when either member removes it, then it no longer appears in the pantry for either member.

### Errors
- Given a member is adding or editing a product, when they try to save it without a name, then it is not saved and they see a message explaining that a name is required.
- Given a member is adding or editing a product, when they try to save it with a quantity equal to or less than zero, then it is not saved and they see a message explaining that the quantity must be greater than zero.

### Edge cases
- Given a member saves a product with an expiry date in the past, when the pantry list is shown, then the product is saved and shown as expired.
- Given a product has passed its expiry date, when the pantry list is shown, then it is still in the pantry, marked as expired, until someone removes it.
- Given a member saves a product without an expiry date, when the pantry list is shown, then the product appears in the list and never appears as close to expiring.
- Given a pantry already contains a product, when a member registers the same product with a different expiry date, then both are kept as two separate products, one per date.

## Out of scope
- Which storage locations are covered, and recording where each product is kept.
- Any link between the pantry and the shopping list or the weekly menu, such as subtracting from the list what is already at home.
- What happens to the registered products and to a person's access if the household is dissolved or one of the two people stops being part of it.
- What the user sees, and what happens to what they typed, when a product cannot be saved for a reason other than a missing name or an invalid quantity (for example, an expiry date that is not understood, or a failure to save while in the supermarket).
- What happens, and what each person sees, when both people edit or remove the same product at the same time.
- What the user sees when the pantry is empty.

## Confirmed decisions
- The owner and their partner share the household. Both can view and modify the products with the same permissions.
- Users can register a product with its expiry date and view the list of products with their dates.
- Success: the household throws away less food because they forgot they had it.
- Each product has a name, a quantity with an optional unit, and an optional expiry date.
- If the same product is bought twice with different expiry dates, they are saved as two separate products, one per date.
- A product cannot be saved without a name or with a quantity equal to or less than zero, and the user sees a message explaining the reason.
- A past expiry date is accepted, and the product is shown as expired immediately.
- The pantry is shared by the whole household: either person can add, edit or remove products, and both see the same pantry.
- Products whose expiry date has passed are shown as expired and stay in the pantry until someone removes them.
- Products without an expiry date, such as salt or rice, are allowed and never appear as close to expiring.
