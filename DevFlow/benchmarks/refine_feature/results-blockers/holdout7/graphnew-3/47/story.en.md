# Adjust a recipe to a different number of people

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a person in a shared household, I want to adjust a recipe to a different number of people, so that I no longer have to recalculate ingredient quantities by hand when I cook for guests or for just one person.

## Context and problem
Two people (the owner and their partner) share one household and keep their recipes in a shared recipe book. The app is mostly used on a phone, often in the kitchen while cooking. Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number). Today, when they cook for a different number of people than the recipe was written for, they have to recalculate the quantities by hand.

## Business rules
- Either person in the household can adjust any recipe in the shared recipe book to a different number of people, with the same permissions.
- The adjusted quantities are only shown while viewing the recipe. The saved recipe and its original number of people never change.
- Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity).
- An ingredient without a quantity, such as "sal al gusto", stays exactly as it is, without a number.
- Units are never converted: 1500 g stays as 1500 g and is not shown as 1.5 kg.
- Quantities are shown with at most one decimal.
- Ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.
- The number of people must be a whole number from 1 to 12.
- A recipe that does not say how many people it serves cannot be adjusted.

## Acceptance criteria
### Happy path
- Given a recipe written for 4 people with ingredients that have quantities, when either person in the household adjusts it to 2 people while viewing it, then every ingredient quantity is shown halved, with the same units.
- Given an adjusted recipe, when the person leaves the recipe and opens it again, then the saved recipe and its original number of people are unchanged.
- Given a recipe with an ingredient without a quantity (for example, "sal al gusto"), when the recipe is adjusted, then that ingredient is shown exactly as before, without a number.
- Given a recipe with an ingredient of 1500 g, when the recipe is adjusted, then the quantity stays in grams and is not shown as kilograms.

### Errors
- Given a recipe, when the person enters a number of people that is not a whole number from 1 to 12, then an error message is shown and the quantities are not changed.
- Given a recipe that does not say how many people it serves, when the person tries to adjust it, then a message asks them to add that number to the recipe first, and no adjustment is made.

### Edge cases
- Given an adjusted quantity with more than one decimal, when it is shown, then it appears with at most one decimal.
- Given an ingredient counted in pieces (for example, eggs), when the adjusted amount is not a whole number, then it is rounded up to the next whole piece.
- Given the number of people entered is 1 or 12, when the recipe is adjusted, then the adjustment is accepted.

## Out of scope
- Applying the adjusted number of people to the weekly menu and to the shopping list (#39).

## Open questions
These points do not block the work.
- What should be shown when an adjusted quantity is so small that, with one decimal, it would become 0 (for example, 0.02 kg of a spice)?
- How is an ingredient recognised as counted in pieces (for example, "3 huevos" with no unit) so that it is rounded up?

## Confirmed decisions
- Either person in the household can adjust any recipe in the shared recipe book to a different number of people.
- The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change.
- Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity).
- An ingredient without a quantity, such as "sal al gusto", stays exactly as it is, without a number.
- Units are never converted: 1500 g stays as 1500 g and is not shown as 1.5 kg.
- Quantities are shown with at most one decimal, and ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.
- The number of people must be a whole number from 1 to 12; any other value shows an error message and the quantities are not changed.
- If a recipe does not say how many people it serves, it cannot be adjusted, and the user sees a message asking them to add that number to the recipe first.
- Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person.
