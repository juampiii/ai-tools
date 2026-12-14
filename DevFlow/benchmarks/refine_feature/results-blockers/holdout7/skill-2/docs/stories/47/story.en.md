# Adjust a recipe to a different number of people

**Work item:** #47 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As a member of the household, I want to adjust a recipe to the number of people who will eat, so that I cook the right amounts of each ingredient.

## Context and problem

- From the work item #47: only the title, "Adjust a recipe to a different number of people". No description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and get a shopping list from it.
  - The app is mostly used on a phone, often in the kitchen while cooking.
  - Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items (titles only): #39 "Generate a shopping list from the weekly menu"; "Plan the weekly menu"; "Shared recipe book".

Problem: when cooking for a different number of people than the recipe is written for, the household has to work out the new amounts by hand. Expected result: the user chooses the number of people and sees every ingredient amount adjusted.

## Business rules

- The user can choose the number of people for the recipe they are viewing. The adjustment only changes what is shown; the saved recipe is not changed.
- The number of people must be a whole number from 1 to 12. Any other value shows an error message and the quantities are not changed.
- A recipe can only be adjusted if it states how many people it serves. Otherwise it cannot be adjusted, and the user sees a message asking them to add that number to the recipe first.
- Every ingredient with a quantity changes in the same proportion as the number of people (from 4 to 2 people halves every quantity).
- An ingredient without a quantity, such as "sal al gusto", stays exactly as it is, without a number.
- Quantities are shown with at most one decimal.
- Ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.

## Acceptance criteria

### Happy path

- Given a recipe for 4 people with "400 g de harina", when the user chooses 2 people, then the recipe shows "200 g de harina".
- Given an ingredient without a quantity ("sal al gusto"), when the user changes the number of people, then it is shown exactly as before.

### Errors

- Given a recipe, when the user enters a number that is not a whole number from 1 to 12 (for example 0, 13 or 2.5), then an error message is shown and the quantities stay as they were.
- Given a recipe that does not state how many people it serves, when the user tries to adjust it, then a message asks them to add that number to the recipe first and nothing is adjusted.

### Edge cases

- Given an ingredient counted in pieces whose adjusted amount is not whole (for example 3 eggs for 4 people, adjusted to 2 people gives 1.5), then it is shown rounded up to the next whole piece (2).
- Given an adjusted quantity with more than one decimal, then it is shown with at most one decimal.

*Criteria for the points in the open questions are added when they are confirmed.*

## Out of scope

- Using the adjusted amounts in the weekly menu or the shopping list (#39).
- Converting units (for example, 1000 g to 1 kg).
- Saving the adjusted amounts in the recipe.
- What is shown when an adjusted quantity is smaller than one decimal can show (for example 0.02 kg): out of scope for now (round 2).

## Confirmed decisions

- Role, capability and benefit as in the user story (round 1).
- Allowed numbers of people: whole numbers from 1 to 12; invalid values show an error and change nothing (round 1).
- A recipe with no stated number of people cannot be adjusted and prompts the user to add it (round 1).
- The adjustment is only a view; the saved recipe does not change (round 1).
- Proportional scaling, unchanged lines without a quantity, at most one decimal, pieces rounded up (round 1).
- Out of scope: menu and shopping list use, unit conversion (round 1); very small results (round 2).

## Pending proposals

Round 2 (all pending confirmation):

1. **Which ingredients are "counted in pieces".** An ingredient with a quantity and no unit (such as "2 huevos") is counted in pieces. Ingredients with a unit (g, ml, cucharadas...) follow the one-decimal rule.
2. **How decimals are rounded.** Quantities are rounded to the nearest tenth, and a whole result is shown without a decimal (2, not 2.0).

Round 2 proposals 1 and 2 were asked again in round 3: the replies repeated the existing rule and did not confirm or correct them. Refinement was paused by the user with both proposals unconfirmed, so the story is not ready for technical planning.

## Open questions

1. How is a "piece" ingredient recognised? See proposal 1. **Blocking:** it decides which ingredients are rounded up.
2. How are decimals rounded, and how are whole results shown? See proposal 2. **Blocking:** it defines the acceptable result.

## Dependencies

- "Shared recipe book": the number of people a recipe serves is added and edited with the recipe. This story assumes that the user can add it there.
- #39 "Generate a shopping list from the weekly menu": no link in this story, since using adjusted amounts there is out of scope.
