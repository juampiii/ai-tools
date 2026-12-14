# Adjust a recipe to a different number of people

**Work item:** #47 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of the household, I want to see a recipe with its ingredient quantities adjusted to a different number of people, so that I can cook the right amount without doing the maths myself.

## Context and problem

- From the work item #47: only the title, "Adjust a recipe to a different number of people". There is no description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and get a shopping list from it.
  - The app is mostly used on a phone, often in the kitchen while cooking.
  - Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items (titles only): #39 "Generate a shopping list from the weekly menu", "Plan the weekly menu", "Shared recipe book".
- Problem: a recipe is written for a fixed number of people, but the household sometimes cooks for more or fewer.

## Business rules

1. The adjustment is only a view while the recipe is being viewed. The saved recipe and its original number of people never change.
2. Every ingredient with a quantity changes in the same proportion as the number of people (for example, from 4 to 2 people halves every quantity).
3. An ingredient without a quantity, such as "sal al gusto", stays exactly as written.
4. Units are never converted: 1500 g stays as 1500 g and is not shown as 1.5 kg.
5. Quantities are shown with at most one decimal.
6. Ingredients counted in pieces, such as eggs, are rounded up to the next whole piece.
7. The number of people must be a whole number from 1 to 12. Any other value shows an error message and the quantities are not changed.
8. A recipe that does not say how many people it serves cannot be adjusted. The user sees a message asking them to add that number to the recipe first.

## Acceptance criteria

### Happy path

- Given a recipe for 4 people with "200 g harina", when the user sets 2 people, then the recipe shows "100 g harina".
- Given a recipe for 4 people with "1500 g patatas", when the user sets 2 people, then it shows "750 g patatas", and when the user sets 6 people, then it shows "2250 g patatas", never "2.3 kg".
- Given a recipe for 4 people with "sal al gusto", when the user changes the number of people, then that line is unchanged.
- Given an adjusted recipe, when the user leaves the recipe and opens it again, then it shows the original quantities and the original number of people.

### Errors

- Given a recipe, when the user enters 0, 13, a negative number, a decimal number or something that is not a number, then an error message is shown and the quantities stay as they were.
- Given a recipe that does not say how many people it serves, when the user tries to adjust it, then a message asks them to add that number to the recipe first, and no quantities change.

### Edge cases

- Given an ingredient counted in pieces, such as "3 huevos" in a recipe for 4 people, when the user sets 2 people, then it shows "2 huevos" (1.5 rounded up).
- Given a quantity that results in more than one decimal (for example 10 g in a recipe for 4 people, adjusted to 3 people, gives 7.5 g), then it is shown with at most one decimal.
- Given the limits, when the user sets 1 person or 12 people, then the adjustment is accepted.

## Out of scope

- Saving a different number of people for a recipe.
- Using the adjusted number of people in the weekly menu or in the shopping list (#39); that belongs to those items.
- Converting units.
- Deferred by the user ("out of scope for now"): defining how an ingredient counted in pieces is told apart from one measured in a unit; defining how decimals are rounded and what is shown for results that would round to zero; and any limit on the recipe's own number of people.

## Confirmed decisions

- The adjustment is a temporary view and the saved recipe never changes (round 1, items 1 and 2).
- Proportional scaling from the recipe's own number of people; a recipe without that number cannot be adjusted (round 1, item 2).
- Ingredients without a quantity stay as written; quantities without a unit are scaled like the others (round 1, item 3).
- No unit conversion, at most one decimal, pieces rounded up, 1 to 12 people with an error otherwise (round 1, item 4).
- Menu and shopping list are out of scope (round 1, item 5).
- The three round 2 proposals (how pieces are recognised, rounding and very small results, limit on the recipe's own number of people) were not adopted: the user left them out of scope for now and asked to close the story.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- Relates to #39 "Generate a shopping list from the weekly menu" and "Plan the weekly menu": whether they reuse the adjusted number of people is not decided here.
