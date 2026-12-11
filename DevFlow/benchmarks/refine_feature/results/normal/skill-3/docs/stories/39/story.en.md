# Generate a shopping list from the weekly menu

**Work item:** #39 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household, I want to generate the shopping list from the weekly menu, so that the two of us no longer work out by hand what to buy.

## Context and problem

- From the work item #39: only the title, "Generate a shopping list from the weekly menu". No description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The list is used on a phone in the supermarket.
  - Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items, by title only: #40 "Manage the household shopping list"; "Plan the weekly menu"; "Shared recipe book".

## Business rules

- The shopping list is shared by the whole household: either person can generate it, and both see the same list.
- The list is generated from the whole current weekly menu. Choosing only some days or meals is not possible.
- Equal ingredients from different recipes are added up into one line when the unit is the same.
- Equal ingredients with different units stay as separate lines. Nothing is converted.
- An ingredient without quantity (for example "sal al gusto") appears once, without a number.
- If the menu changes after the list was generated, the list is regenerated only when a user asks for it.
- When the list is regenerated, items already marked as bought are kept, even if the new menu no longer needs them.
- If the menu is empty, no list is generated and the user sees a message saying there is nothing to generate.

## Acceptance criteria

*(Only for confirmed rules. The regeneration and matching criteria will be added when Round 2 is resolved.)*

### Happy path

- Given a weekly menu with recipes, when a household member generates the list, then the list contains the ingredients of every recipe in the menu.
- Given two recipes in the menu that use the same ingredient with the same unit, when the list is generated, then it shows one line with the quantities added up (for example 200 g and 300 g of flour give 500 g of flour).
- Given one household member generated the list, when the other member opens the shopping list, then they see the same list.
- Given the menu changed after the list was generated, when a user asks to regenerate it, then the list reflects the current menu.
- Given the menu changed after the list was generated, when nobody asks to regenerate it, then the list stays as it was.

### Edge cases

- Given the same ingredient with different units in different recipes, when the list is generated, then each unit has its own line and no quantity is converted.
- Given an ingredient without quantity used in one or more recipes, when the list is generated, then it appears once, without a number.
- Given some items are marked as bought, when the list is regenerated, then those items are still marked as bought.
- Given an item is marked as bought and the new menu no longer needs it, when the list is regenerated, then the item stays on the list as bought.

### Errors

- Given the weekly menu is empty, when a user asks to generate the list, then no list is generated and the user sees a message saying there is nothing to generate.

## Out of scope

- Adding items by hand, marking items as bought and clearing the list: they belong to #40 "Manage the household shopping list" (confirmed).
- Generating the list from only some days or meals of the menu (confirmed by the whole-menu rule).
- Matching ingredient names that are written differently (capital letters, accents, singular and plural): out of scope for now (Round 2, answer 4).
- Recipes without ingredients: out of scope for now (Round 2, answer 6).
- What regeneration does to items added by hand: out of scope for now (Round 3, answer 2). Adding them is already #40's.
- Defining when two ingredient names count as "the same ingredient": out of scope for now (Round 3, answer 3). The story only says that equal ingredients with the same unit are added up.

## Confirmed decisions

- The list is shared by the household, and either person can generate it (Round 1, answer 1).
- The benefit is that the two people no longer work out by hand what to buy (Round 1, answer 1).
- The list covers the whole weekly menu (Round 1, proposal 2, "ok").
- Combining rules: same name and same unit are added up; different units stay separate with no conversion; ingredients without quantity appear once without a number (Round 1, answer 3).
- Regeneration is on request, keeps the items marked as bought, and leaves manual additions, marking as bought and clearing to #40 (Round 1, answer 4).
- An empty menu shows a "nothing to generate" message (Round 1, answer 5).
- Bought items stay on the list as bought after regeneration, even if the new menu no longer needs them (Round 2, proposal 1, "ok").

## Pending proposals

Round 3 (pending confirmation; an "ok" confirms all of them). Only the points that the Round 2 replies left unanswered:

1. **Bought item that now needs more.** If an item marked as bought is still in the menu but now needs a larger quantity, the bought line stays as it is and the extra amount appears as a new line that is not bought. *(Blocking.)*
2. **Same ingredient with and without quantity.** If one recipe gives a quantity and another gives none (for example "2 tomatoes" and "tomate al gusto" written with the same name), both lines are shown. *(Non-blocking.)*

## Open questions

Round 3 (each has a proposal above):

1. **Blocking.** What happens to a bought item whose needed quantity grew? (Proposal 1)
2. **Non-blocking.** Same ingredient with and without a quantity. (Proposal 2)

Note: the user ruled the definition of "the same ingredient" out of scope. It is recorded under Out of scope. It is a risk for planning, because it decides when quantities are added up.

## Dependencies

- "Plan the weekly menu" provides the menu this list is built from.
- "Shared recipe book" provides the recipes and their ingredients.
- #40 "Manage the household shopping list" provides marking items as bought, adding by hand and clearing. The rule that regeneration keeps bought items depends on it.
