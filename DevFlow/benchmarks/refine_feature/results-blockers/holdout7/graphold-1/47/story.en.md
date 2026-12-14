# Adjust a recipe to a different number of people

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of a two-person household (the owner or their partner), I want to adjust any recipe in the shared recipe book to a different number of people, so that I no longer have to recalculate ingredient quantities by hand when I cook for guests or for just one person.

## Context and problem
- The owner and their partner share one household and keep recipes in a shared recipe book. The app is mostly used on a phone, often in the kitchen while cooking.
- Recipe ingredients have a name, an optional quantity and an optional unit (a line like "salt to taste" has no number).
- Today, when they cook for a different number of people than the recipe was written for, they have to recalculate the quantities by hand.
- Success is that the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person.

## Business rules
- Either person in the household can adjust any recipe in the shared recipe book to a different number of people.
- The adjusted quantities are only shown while viewing the recipe. The saved recipe and its original number of people never change.
- Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity).
- Ingredients without a quantity are shown exactly as in the original recipe, unchanged.
- Quantities are shown with at most one decimal.
- Ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.
- The number of people must be a whole number from 1 to 12.
- A recipe that does not state how many people it is meant for cannot be adjusted.

## Acceptance criteria
### Happy path
- Given a recipe for 4 people is open, when either person chooses 2 people, then every ingredient with a quantity is shown halved.
- Given a recipe is open and adjusted to a different number of people, when the person views the ingredients, then the saved recipe and its original number of people remain unchanged.
- Given a recipe contains an ingredient without a quantity (for example "salt to taste"), when the person adjusts the number of people, then that ingredient is shown the same as in the original recipe.
- Given an adjusted quantity is not a whole number, when it is shown, then it has at most one decimal.
- Given an ingredient counted in pieces (for example eggs) results in a fractional quantity, when the quantities are adjusted, then it is rounded up to the next whole piece.

### Errors
- Given a recipe is open, when the person enters a number of people that is not a whole number from 1 to 12, then an error message is shown and the quantities are not changed.
- Given a recipe does not state how many people it is meant for, when the person tries to adjust it, then a message asks them to add that number to the recipe first and the quantities are not changed.

### Edge cases
- Given a recipe is adjusted, when the person leaves the recipe view, then nothing is saved and the recipe keeps its original quantities and number of people.

## Out of scope
- Adjusting cooking times.
- Adjusting the text of the preparation steps.
- Using the adjusted quantities in the weekly menu or the shopping list.
- Deciding what is shown when an adjusted quantity is so small that it would display as 0 with one decimal (for example 0.04 of a tablespoon).
- Deciding how ingredients are identified as "pieces" (such as eggs) for rounding up, given that the unit is optional.

## Confirmed decisions
- Either person in the household can adjust any recipe in the shared recipe book to a different number of people.
- The adjusted quantities are only shown while viewing the recipe; the saved recipe and its original number of people never change.
- Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity).
- Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person.
- Cooking times and the text of the preparation steps are not adjusted in this story.
- Using the adjusted quantities in the weekly menu or the shopping list is out of scope for this story.
- Ingredients without a quantity are shown the same as in the original recipe, unchanged.
- Quantities are shown with at most one decimal, and ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.
- The number of people must be a whole number from 1 to 12; any other value shows an error message and the quantities are not changed.
- If a recipe does not state how many people it is meant for, it cannot be adjusted; a message asks to add that number to the recipe first.
