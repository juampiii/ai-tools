# Generate a shopping list from the weekly menu

**Work item:** #39 (parent epic #33, "Shared household meal planning and shopping"). No link provided.
**Status:** Ready for technical planning

## User story

As a member of the household, I want to generate the shared shopping list from the weekly menu, so that the two of us stop calculating by hand what to buy.

## Context and problem

- From the work item #39: only the title, "Generate a shopping list from the weekly menu". No description.
- From the epic #33: two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Neighbouring items (titles only): #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book".

## Business rules

1. The shopping list is shared by the whole household, and any member can generate it.
2. The list covers all the recipes of the planned week's menu.
3. The same ingredient (same name) used by several recipes appears once. Quantities are added when the unit is the same. If the units differ, the ingredient has one line per unit and nothing is converted. An ingredient without quantity (for example "sal al gusto") appears once, without a number.
4. This story only generates the list. Adding items by hand, marking items as bought and emptying the list belong to #40.
5. If the menu changes after the list was generated, the user regenerates the list when they ask for it. Items already marked as bought are kept.
6. If the menu has no meals, the user sees a message saying there is nothing to generate.

## Acceptance criteria

### Happy path

- Given a planned week with several recipes, when any household member generates the list, then the list contains the ingredients of all those recipes and both members see the same list.
- Given two recipes of the week that use the same ingredient with the same unit, when the list is generated, then the ingredient appears once with the quantities added.
- Given two recipes that use the same ingredient with different units, when the list is generated, then the ingredient appears in one line per unit, with no conversion.
- Given a recipe with an ingredient without quantity ("sal al gusto"), when the list is generated, then that ingredient appears once, without a number.
- Given a generated list with some items marked as bought and a menu that changed afterwards, when the user asks to regenerate it, then the list reflects the current menu and the items already marked as bought are still in the list.

### Errors

- Given a menu with no meals, when the user tries to generate or regenerate the list, then the user sees a message saying there is nothing to generate.

## Out of scope

- Choosing a week other than the planned one (for now).
- How a recipe repeated in the week is counted, and any scaling of quantities by portions or number of people (for now).
- Adding items by hand, marking items as bought and emptying the list (#40).
- On regeneration, whether a bought item keeps the same line and quantity, and whether an already bought ingredient is added again (for now).
- On regeneration, what happens to items added by hand and not bought. It is not defined by this story.
- When regenerating with an empty menu, what happens to the existing list (for now).
- A rule for recipes without ingredients. It is not defined by this story.

## Confirmed decisions

- The list covers the planned week only. Other weeks are left out for now.
- Ingredient combination as in business rule 3.
- The boundary with #40 is the one in business rule 4. Regeneration after a menu change is part of this story and keeps the items already bought.
- The list is shared by the household and any member can generate it. The benefit is that the two people stop calculating by hand what to buy.
- The details of regeneration (same line and quantity for bought items, no duplicate of a bought ingredient, hand-added items, empty menu on regeneration) were deliberately left out of scope for now, not forgotten.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- #40 "Manage the household shopping list": it provides marking items as bought and adding items by hand. Regeneration keeps the items marked as bought.
- "Plan the weekly menu" and "Shared recipe book": provide the menu and the ingredients this story reads.
