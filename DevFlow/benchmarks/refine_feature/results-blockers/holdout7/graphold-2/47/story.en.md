# Adjust a recipe to a different number of people

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a person in the household (the owner or their partner), I want to adjust a recipe to a different number of people, so that I no longer have to recalculate ingredient quantities by hand when I cook for guests or for just one person.

## Context and problem
Two people (the owner and their partner) share one household and keep their recipes in the app. They mostly use the app on a phone, often in the kitchen while cooking. Recipe ingredients have a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number. Today, when they cook for a different number of people than the recipe was written for, they must recalculate every quantity by hand. This work item is part of the epic "Shared household meal planning and shopping" (#33).

## Business rules
- Both people in the household can adjust any recipe of the household.
- The adjusted quantities are only shown while viewing the recipe. The saved recipe and its original number of people never change.
- A recipe can only be adjusted if it states the number of people it serves.
- The new number of people must be a whole number from 1 to 12.
- Every ingredient with a quantity is changed in the same proportion as the number of people. For example, going from 4 to 2 people halves every quantity.
- Quantities are shown with a maximum of one decimal.
- Ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.
- Ingredients without a quantity are shown exactly as in the original recipe.
- Units are never converted. For example, 1500 g stays as 1500 g and is not shown as 1.5 kg.

## Acceptance criteria
### Happy path
- Given a household recipe written for 4 people, when either person of the household adjusts it to 2 people, then every ingredient with a quantity is shown with half of its original quantity.
- Given a household recipe that states its number of people, when a person adjusts it to a valid number of people, then the quantities are recalculated in the same proportion as the number of people.
- Given a recipe that has been adjusted, when the person leaves the recipe and views it again, then the saved recipe and its original number of people are unchanged.

### Errors
- Given a recipe that does not state how many people it serves, when a person tries to adjust it, then it is not adjusted and a message asks them to add that number to the recipe first.
- Given a recipe being viewed, when the person enters a number of people that is zero, negative, empty, greater than 12 or not a whole number, then an error message says the number of people must be a whole number from 1 to 12, and the quantities do not change.

### Edge cases
- Given an ingredient without a quantity (for example "sal al gusto"), when the recipe is adjusted, then that ingredient is shown exactly as in the original recipe.
- Given an adjusted quantity with more than one decimal, when it is shown, then it has a maximum of one decimal.
- Given an ingredient counted in pieces (for example eggs) whose adjusted quantity is not a whole number, when it is shown, then it is rounded up to the next whole piece.
- Given an ingredient with a large adjusted quantity (for example 1500 g), when it is shown, then its original unit is kept and it is not converted (it is not shown as 1.5 kg).

## Out of scope
- Using the adjusted number of people in the weekly menu or in the shopping list.
- Defining how the person enters the new number of people (for example typing a number or using plus and minus buttons) and exactly what they see when finished on the phone.
- Defining what is shown when an adjusted quantity would appear as 0 with one decimal (for example 0.02 tablespoons).
- Defining how ingredients counted in pieces (eggs, garlic cloves) are identified for rounding up to the next whole piece.

## Confirmed decisions
- Both people in the household can adjust any recipe of the household.
- The adjusted quantities are only shown while viewing the recipe. The saved recipe and its original number of people never change.
- Every ingredient with a quantity is changed in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity).
- If a recipe does not say how many people it serves, it cannot be adjusted, and the user sees a message asking them to add that number to the recipe first.
- Success is: the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person.
- The number of people must be a whole number from 1 to 12. Any other value shows an error message and the quantities do not change.
- Quantities are shown with a maximum of one decimal. Ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.
- Ingredients without a quantity are shown the same as in the original recipe, without any change.
- Units are never converted: 1500 g stays as 1500 g and is not shown as 1.5 kg.
