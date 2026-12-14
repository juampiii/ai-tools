# Adjust a recipe to a different number of people

**Work item:** #47 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of the household, I want to see a recipe with its ingredient quantities adjusted to a different number of people, so that I can cook the right amount of food.

## Context and problem

- From the work item #47: only the title, "Adjust a recipe to a different number of people". There is no description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and get a shopping list from it.
  - The app is mostly used on a phone, often in the kitchen while cooking.
  - Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu", "Plan the weekly menu", "Shared recipe book".

## Business rules

1. Any member of the household who is viewing a recipe can choose a number of people and see the ingredient quantities adjusted.
2. The adjustment is only a view. The saved recipe and its original number of people never change.
3. The number of people must be a whole number from 1 to 12. Any other value shows an error message and the quantities are not changed.
4. A recipe that does not say how many people it serves cannot be adjusted. The user sees a message asking them to add that number to the recipe first.
5. Every ingredient with a quantity changes in the same proportion as the number of people (from 4 to 2 people halves every quantity).
6. An ingredient without a quantity, such as "sal al gusto", stays exactly as it is, without a number.
7. Units are never converted: 1500 g stays as 1500 g, not 1.5 kg.
8. Quantities are shown with at most one decimal. Ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.

## Acceptance criteria

### Happy path

- Given a recipe for 4 people with "400 g de harina", when the user chooses 2 people, then the ingredient shows "200 g de harina" and the saved recipe still says 4 people and 400 g.
- Given a recipe with "sal al gusto", when the user chooses another number of people, then that line stays as "sal al gusto", without a number.
- Given a recipe with "1500 g de patata" for 4 people, when the user chooses another number of people, then the unit stays in grams.

### Errors

- Given a recipe that can be adjusted, when the user enters 0, 13, a negative number, a decimal number, or something that is not a number, then an error message is shown and the quantities stay as they were.
- Given a recipe that does not say how many people it serves, when the user tries to adjust it, then a message asks them to add that number to the recipe first and no quantities change.

### Edge cases

- Given an ingredient counted in pieces (for example 2 eggs for 4 people), when the user chooses 5 people, then it shows 3 eggs (2.5 rounded up).
- Given an ingredient with a quantity that is not counted in pieces, when the result has more than one decimal, then it is shown with at most one decimal.
- Given a recipe adjusted to another number of people, when the user leaves it and opens it again, then it shows the saved quantities and the original number of people.

## Out of scope

- Using the adjusted number of people in the weekly menu or in the shopping list (#39). Those belong to their own items.
- Saving the adjusted quantities in the recipe.
- Converting units.
- What is shown when an adjusted quantity becomes so small that it rounds to 0.
- Defining how the app recognizes that an ingredient is counted in pieces. This story only states the rounding rule for such ingredients (rule 8).

## Confirmed decisions

- Role, capability and benefit as in the user story.
- The adjustment is a temporary view only; the recipe is never modified.
- The adjusted number of people does not affect the weekly menu or the shopping list; that is handled in other items.
- Rules 3 to 8 come from the user's own answers to the questions of round 1.
- Rule 8 stays as written, including rounding up pieces (confirmed by the user).
- How pieces are recognized and how very small results are shown are out of scope for this story, by the user's decision. The user asked to close the story with this exclusion.

## Pending proposals

None.

## Open questions

None.

## Dependencies

None. The relation with #39 "Generate a shopping list from the weekly menu" and "Plan the weekly menu" is left out of this story.
