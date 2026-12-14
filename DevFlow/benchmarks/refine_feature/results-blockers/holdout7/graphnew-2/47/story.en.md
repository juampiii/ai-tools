# Adjust a recipe to a different number of people

**Work item:** #47
**Status:** Ready for technical planning

## User story
As a member of the household (the owner or their partner), I want to see a recipe with its ingredient quantities adjusted to a different number of people, so that we no longer recalculate ingredient quantities by hand when we cook for guests or for just one person.

## Context and problem
The owner and their partner share one household and speak Spanish. They keep recipes in a shared recipe book, plan the week's menu and get a shopping list from it. The app is mostly used on a phone, often in the kitchen while cooking. Recipe ingredients have a name, an optional quantity and an optional unit. For example, a line like "sal al gusto" has no number.

When they cook for a different number of people than the recipe was written for, they have to recalculate the quantities by hand. The work item has only a title and no description.

## Business rules
- Both the owner and their partner can adjust any recipe in the household's shared recipe book.
- Adjusting a recipe only changes the quantities shown while viewing it. The saved recipe and its original number of people never change.
- Every ingredient with a quantity changes in the same proportion as the number of people. For example, going from 4 to 2 people halves all quantities.
- Quantities are shown with at most one decimal.
- Ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.
- The number of people must be a whole number from 1 to 12.
- An ingredient without a quantity, such as "sal al gusto", stays exactly the same, with no number.
- A recipe that does not state how many people it is for cannot be adjusted.

## Acceptance criteria
### Happy path
- Given a recipe for 4 people, when either household member adjusts it to 2 people, then every ingredient quantity is shown halved.
- Given a recipe being viewed with adjusted quantities, when the user leaves and the recipe is opened again, then the saved recipe and its original number of people are unchanged.
- Given a recipe with an ingredient counted in pieces, when the user adjusts the number of people and the result is not a whole number, then that quantity is rounded up to the next whole piece.
- Given a recipe with an ingredient quantity that results in more than one decimal, when the user adjusts the number of people, then the quantity is shown with at most one decimal.
- Given a recipe with an ingredient without a quantity, such as "sal al gusto", when the user adjusts the number of people, then that ingredient is shown exactly as before, without a number.

### Errors
- Given a recipe being viewed, when the user enters a number of people that is not a whole number from 1 to 12, then an error message is shown and the quantities do not change.
- Given a recipe that does not state how many people it is for, when the user tries to adjust it, then the recipe is not adjusted and a message asks the user to add that number to the recipe first.

### Edge cases
- Given a recipe being viewed, when the user adjusts it to 1 person or to 12 people, then the quantities are recalculated, because both are valid values.
- Given a recipe being viewed, when the user enters 0 or 13, then an error message is shown and the quantities do not change.

## Out of scope
- Using the adjusted quantities in the weekly menu.
- Using the adjusted quantities in the shopping list.

## Confirmed decisions
- Both the owner and their partner can adjust any recipe in the household's shared recipe book.
- The adjusted quantities are only shown while viewing the recipe. The saved recipe and its original number of people never change.
- Success is that the two people no longer recalculate ingredient quantities by hand when they cook for guests or for just one person.
- Using the adjusted quantities in the weekly menu or the shopping list is out of scope for this story.
- All ingredients with a quantity change in the same proportion as the number of people. For example, from 4 to 2 people, all quantities are halved.
- Quantities are shown with at most one decimal. Ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.
- The number of people must be a whole number from 1 to 12. Any other value shows an error message and the quantities do not change.
- An ingredient without a quantity, such as "sal al gusto", stays exactly the same, with no number.
- If a recipe does not state how many people it is for, it cannot be adjusted. The user sees a message asking them to add that number to the recipe first.

## Open questions
These questions do not block the story.
- When a recipe is opened, which number of people is shown at first (the recipe's original number), and how does the user choose the new number (typing it, plus/minus buttons)?
- What should be shown when an adjusted quantity is very small (for example, 0.04 of a tablespoon would become 0 with one decimal), and how are ingredients counted in pieces recognised when they have no unit?
