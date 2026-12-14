# Adjust a recipe to a different number of people

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of the household, I want to adjust a recipe to a different number of people, so that I no longer recalculate ingredient quantities by hand when we cook for guests or for just one person.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book. The app is mostly used on a phone, often in the kitchen while cooking. Recipe ingredients have a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number. Today the two people have to recalculate ingredient quantities by hand when they cook for a different number of people than the recipe was written for.

## Business rules
- Either person in the household can adjust any recipe in the shared recipe book.
- Every ingredient with a quantity is changed in the same proportion as the number of people. For example, going from 4 to 2 people halves every quantity.
- The number of people must be a whole number from 1 to 12.
- A recipe can be adjusted only if it says how many people it serves.
- The adjusted quantities are only shown while viewing the recipe. The saved recipe and its original number of people never change.

## Acceptance criteria
### Happy path
- Given a recipe written for 4 people, when either household member sets the number of people to 2, then every ingredient with a quantity is shown halved.
- Given a recipe written for 2 people, when either household member sets the number of people to 4, then every ingredient with a quantity is shown doubled.
- Given a recipe in the shared recipe book, when either household member, whether or not they created it, adjusts it to a whole number of people from 1 to 12, then the quantities are recalculated in the same proportion.
- Given an adjusted recipe, when the user leaves the view and opens the recipe again, then the saved recipe and its original number of people are unchanged.

### Errors
- Given a recipe, when the user enters a number of people that is not a whole number from 1 to 12, then an error message is shown and the quantities are not changed.
- Given a recipe that does not say how many people it serves, when the user tries to adjust it, then a message asks them to add that number to the recipe first, and the recipe is not adjusted.

## Out of scope
- Reflecting the adjustment in the weekly menu.
- Reflecting the adjustment in the shopping list.

## Confirmed decisions
- Either of the two household members can adjust any recipe in the household.
- Either person in the household can adjust any recipe in the shared recipe book to a different number of people.
- Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity).
- The number of people must be a whole number from 1 to 12. Any other value shows an error message and the quantities are not changed.
- If a recipe does not say how many people it serves, it cannot be adjusted. The user sees a message asking them to add that number to the recipe first.
- The adjusted quantities are only shown while viewing the recipe. The saved recipe and its original number of people never change.
- Success is that the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person.
- Only the recipe is adjusted. The weekly menu and the shopping list are outside this story.

## Open questions
- When the calculation gives impractical quantities (for example 1.5 eggs or 0.25 of an onion), are they shown as they are, rounded, or handled some other way? Are ingredients without a quantity, such as "sal al gusto", shown unchanged?
