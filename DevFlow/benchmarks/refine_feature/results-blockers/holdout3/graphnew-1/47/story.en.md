# Keep track of pantry items and their expiry dates

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of the household (the owner or their partner), I want to keep track of the pantry items we have and their expiry dates, so that we throw away less food because we forgot it was there.

## Context and problem
The owner and their partner share one household. Their food is kept in the kitchen cupboards, the fridge and the freezer. The app is used mostly on a phone. It is part of the epic "Shared household meal planning and shopping" (#33). Work item #47 has only a title, so this story is based on the confirmed decisions below.

The problem is that food gets forgotten and then thrown away. The household needs a shared pantry list that shows what they have and when it expires. Success is that the household throws away less food because they forgot it was there.

## Business rules
- The owner and their partner have the same permissions. Both see the same household pantry, and either can view, add, edit or remove items.
- Each pantry item has a name, a quantity with an optional unit, and an optional expiry date.
- An item cannot be saved without a name.
- An item cannot be saved with a quantity equal to or less than zero.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today.
- An item whose expiry date has already passed is shown as expired. It stays in the pantry until someone removes it.
- Items without an expiry date (such as salt or rice) are allowed and never appear as expiring soon.
- The pantry list can be sorted by expiry date, with the nearest dates first and items without a date at the end.

## Acceptance criteria
### Happy path
- Given a member of the household is in the pantry, when they add an item with a name, a quantity and, optionally, a unit and an expiry date, then the item appears in the shared pantry.
- Given an item exists in the pantry, when either member edits its quantity or expiry date, then the change is saved and both members see it.
- Given an item exists in the pantry, when either member removes it, then it no longer appears in the pantry for either member.
- Given the owner and their partner use the same household, when one of them opens the pantry, then they see the same items the other one sees.
- Given the pantry has items with different expiry dates, when the list is sorted by expiry date, then the nearest dates appear first and items without a date appear at the end.
- Given an item has an expiry date within the next 3 days, including today, when the pantry is shown, then the item is shown as expiring soon.
- Given an item has an expiry date that has already passed, when the pantry is shown, then the item is shown as expired.

### Errors
- Given a member is adding or editing an item, when they try to save it without a name, then the item is not saved and the user sees a message explaining the reason.
- Given a member is adding or editing an item, when they try to save it with a quantity equal to or less than zero, then the item is not saved and the user sees a message explaining the reason.

### Edge cases
- Given an item has no expiry date, when the pantry is shown, then the item is never shown as expiring soon.
- Given an item has an expiry date of today, when the pantry is shown, then the item is shown as expiring soon.
- Given an item's expiry date has passed, when nobody has removed it, then it stays in the pantry shown as expired.
- Given an item has a quantity but no unit, when it is saved, then it is accepted.

## Out of scope
- The relationship with the weekly menu and the shopping list, for example taking what is already in the pantry into account when generating the list.
- Distinguishing whether an item was removed because it was consumed or because it was thrown away.
- Phone notifications or reminders about expiring food.

## Open questions
- If one of the two people leaves the household or separates from the couple, what happens to the pantry and to each person's access? And when an item is removed, is it lost completely or should it be possible to recover it?
- What should happen if an item is added with the same name as one that already exists (is a duplicate allowed, or are the quantities added together)? And can an expiry date that has already passed be set when adding an item?

## Confirmed decisions
- The owner and their partner can view and edit the household pantry items equally.
- Each pantry item has a name, a quantity with an optional unit and an optional expiry date.
- Success is: the household throws away less food because they forgot it was there.
- An item counts as expiring soon when its expiry date is within the next 3 days, including today. Items whose expiry date has already passed are shown as expired, and they stay in the pantry until someone removes them. Phone notifications or reminders about expiring food are out of scope for this story.
- The pantry list can be sorted by expiry date, with the nearest dates first and items without a date at the end. Items without an expiry date (such as salt or rice) are allowed and never appear as expiring soon. An item expires soon if its date is within the next 3 days, including today; those whose date has passed are shown as expired and stay in the pantry until someone removes them.
- Either of the two people in the household can add, edit or remove items, and both see the same pantry. Each item has a name, a quantity with an optional unit and an optional expiry date. An item cannot be saved without a name or with a quantity equal to or less than zero; the user sees a message explaining the reason.
