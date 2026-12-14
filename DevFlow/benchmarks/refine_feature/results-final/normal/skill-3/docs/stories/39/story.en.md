# Generate a shopping list from the weekly menu

**Work item:** #39 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to generate a shopping list from the recipes in our weekly menu, so that I can buy everything the week needs without going through each recipe by hand.

## Context and problem

- From the tracker (work item #39): the description holds only the title.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The list is used on a phone in the supermarket.
  - Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items, by title only: #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book".

Today the household has to read each recipe of the week and write down what to buy. This story gives them the combined list of everything the week's menu needs.

## Business rules

1. Either member of the household can generate the list; both see the same result.
2. The list covers every recipe of the whole planned week.
3. Ingredients from different recipes are combined:
   - The same ingredient with the same unit appears in one line, with the quantities added up.
   - The same ingredient with different units stays in separate lines; nothing is converted.
   - An ingredient without quantity (for example "sal al gusto") appears once, without a number.
4. If the week has no recipes planned, no list is generated and the user is told that the menu is empty.
5. What the household already has at home is not subtracted from the list.
6. If the menu changes after the list was generated, the user regenerates the list on request. Items already marked as bought are kept.
7. Quantities are taken as written in the recipes; they are not scaled to the number of people.
8. Only ingredients written with the same name are combined; variants such as "tomate" and "tomates" are not matched.

## Acceptance criteria

### Happy path

- Given a week with several planned recipes, when either member generates the list, then it contains the ingredients of all those recipes.
- Given two recipes that both use "harina" in grams, when the list is generated, then "harina" appears in one line with the two quantities added.
- Given two recipes that use "leche", one in litres and one in millilitres, when the list is generated, then "leche" appears in two lines, one per unit, and nothing is converted.
- Given one recipe with "sal al gusto", when the list is generated, then "sal" appears once without a number.
- Given a list with some items marked as bought and a menu that has changed, when the user asks to regenerate the list, then the items already marked as bought are kept.

### Errors

- Given a week with no recipes planned, when the user asks for the list, then no list is generated and the user is told the menu is empty.

### Edge cases

- Given the menu changes after the list was generated, when the user does nothing, then the existing list stays as it was.
- Given "tomate" in one recipe and "tomates" in another, when the list is generated, then they appear as two separate lines.

## Out of scope

- Subtracting what the household already has at home.
- Scaling quantities to the number of people.
- Recognising variants of the same ingredient name (singular and plural, synonyms, upper or lower case).
- Choosing which week to generate the list for.
- Special handling of a recipe that is planned more than once in the week.
- Detailed rules for how regeneration treats a bought item when the new menu needs the same ingredient again, and for items added by hand.
- Adding items by hand, marking items as bought and clearing the list: these belong to #40.
- Planning the menu and managing recipes (sibling items).

## Confirmed decisions

- Role: either member of the household can generate the list.
- Scope: the whole planned week; the choice of another week is out of scope for now.
- Combining ingredients: same unit is added up, different units stay separate, no quantity appears once without a number.
- Empty menu: no list is generated and the user is told.
- Regeneration is on request and keeps items already marked as bought. No further regeneration detail was adopted.
- Stock at home, scaling, name variants, repeated recipes and manual items are out of scope for now, as the user decided.
- Manual items, marking as bought and clearing the list belong to #40.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- "Plan the weekly menu" and "Shared recipe book": the list needs recipes and a menu to exist.
- #40 "Manage the household shopping list": it provides the marking of items as bought, which regeneration must keep (rule 6).
