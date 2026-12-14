# Adjust a recipe to a different number of people

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of the household (the owner or their partner), I want to adjust any recipe in the shared recipe book to a different number of people, so that I no longer have to recalculate the ingredient quantities by hand when I cook for guests or for just one person.

## Context and problem
This work item belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. The app is mostly used on a phone, often in the kitchen while cooking.

Recipe ingredients have a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number.

Today, when they cook for a different number of people than the recipe is written for, both people have to recalculate the ingredient quantities by hand.

## Business rules
- Both the owner and their partner can adjust any recipe in the household's shared recipe book.
- The user adjusts a recipe to a different number of people.
- All ingredient quantities change in the same proportion. For example, going from 4 to 2 people, every quantity is halved.
- The number of people must be an integer from 1 to 12.
- Any other value shows an error message, and the quantities do not change.
- A recipe that does not state how many people it is for cannot be adjusted. The user sees a message asking them to add that number to the recipe first.
- Adjusted quantities are shown only while the recipe is being viewed. The saved recipe and its original number of people never change.
- Ingredients without a quantity are shown exactly as in the original recipe, unchanged.
- Quantities are shown with at most one decimal.
- Ingredients that are counted by pieces, such as eggs, are rounded up to the next whole piece.

## Acceptance criteria
### Happy path
- Given a recipe written for 4 people, when the owner adjusts it to 2 people, then every ingredient quantity is shown halved.
- Given a recipe in the shared recipe book, when the owner's partner adjusts it to a different number of people, then the recalculated quantities are shown, the same as for the owner.
- Given a recipe that has been adjusted, when the user leaves the adjusted view and opens the saved recipe, then the original quantities and the original number of people are unchanged.

### Errors
- Given a recipe with a number of people, when the user enters a value that is not an integer from 1 to 12 (for example 0, 13 or a decimal number), then an error message is shown and the quantities do not change.
- Given a recipe that does not state for how many people it is, when the user tries to adjust it, then the recipe cannot be adjusted and a message asks the user to add the number of people to the recipe first.

### Edge cases
- Given a recipe with an ingredient without a quantity (such as "sal al gusto"), when the recipe is adjusted, then that ingredient is shown exactly as in the original recipe.
- Given a recipe for 4 people with 3 eggs, when it is adjusted to 2 people, then 2 eggs are shown (1.5 rounded up to the next whole piece).
- Given a recipe for 4 people with 3 eggs, when it is adjusted to 5 people, then 4 eggs are shown (3.75 rounded up to the next whole piece).
- Given an adjusted quantity that is not a whole number and is not counted by pieces, when it is shown, then it has at most one decimal.
- Given a recipe with a number of people, when the user enters 1 or 12, then the adjustment is accepted and the quantities are recalculated.

## Out of scope
- Adjusting cooking times.
- Adjusting the text of the preparation steps.
- Using the adjusted quantities in the weekly menu.
- Using the adjusted quantities in the shopping list.
- Defining what the user sees when reducing a recipe makes a small quantity become 0 with a single decimal (for example 0.02 of a teaspoon).
- Defining how the app decides which ingredients are counted by pieces (eggs, onions...) and rounded up, as opposed to those that are not (flour, milk). This includes whether the ingredient's unit determines it or the person indicates it when writing the recipe.

## Confirmed decisions
- Both the owner and their partner can adjust any recipe in the household.
- Any person in the household can adjust any recipe in the shared recipe book to a different number of people. All ingredient quantities change in the same proportion (for example, from 4 to 2 people, each quantity is halved). The number of people must be an integer from 1 to 12; any other value shows an error message and the quantities do not change. If a recipe does not state how many people it is for, it cannot be adjusted and the user sees a message asking them to add that number to the recipe first.
- Success: the two people stop recalculating ingredient quantities by hand when they cook for guests or for a single person.
- The adjusted quantities are only shown while the recipe is being viewed; the saved recipe and its original number of people never change. Cooking times and the text of the preparation steps are NOT adjusted in this story (out of scope). Using the adjusted quantities in the weekly menu or in the shopping list is out of scope for this story.
- Ingredients without a quantity are shown exactly as in the original recipe, unchanged.
- Quantities are shown with at most one decimal, and ingredients that are counted by pieces, such as eggs, are rounded up to the next whole piece.
