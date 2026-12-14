# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Needs refinement

## User story
As a member of the household, I want to generate a shared shopping list from the weekly menu, so that neither of us has to work out by hand what to buy.

## Context and problem
Work item #39 has only a title and no description. The household currently has to calculate by hand what to buy for the planned week. The shopping list is shared by the whole household. Either of the two people can generate it, and both see the same list. Success means that the two people no longer calculate by hand what to buy.

## Business rules
- There is a single shopping list shared by the whole household.
- Either of the two people can generate the list from the weekly menu.
- Both people see the same list.
- The list covers all the recipes of the whole planned week.
- Identical ingredients from different recipes are added together into a single line when the unit is the same.
- Ingredients with different units are kept on separate lines, with no conversion.
- An ingredient without a quantity (for example, "salt to taste") appears only once, without a number.
- If the menu changes after the list is generated, the person regenerates the list on request.
- When the list is regenerated, items already marked as bought are kept.
- Adding items by hand, marking items as bought and emptying the list belong to sibling story #40.

## Acceptance criteria
### Happy path
- Given a planned weekly menu with recipes, when either person generates the list from the weekly menu, then a shared shopping list containing the ingredients of all the recipes of the whole planned week is shown.
- Given the same ingredient with the same unit in different recipes, when the list is generated, then it appears as a single line with the quantities added together.
- Given the same ingredient with different units in different recipes, when the list is generated, then each unit appears on its own separate line, with no conversion.
- Given an ingredient without a quantity, when the list is generated, then it appears only once, without a number.
- Given a list that has already been generated, when one person generates or views it, then the other person sees the same shared list.
- Given the weekly menu changed after the list was generated, when a person requests regeneration, then the list is regenerated and items already marked as bought are kept.

### Errors
- Given an empty menu, when a person tries to generate the list, then a message is shown saying there is nothing to generate.

### Edge cases
- Given that both people generate the list at the same time, when both requests are processed, then both see the same resulting list, because only one shared list exists.

## Out of scope
- Deducting what the household already has in stock.
- Defining whether the weekly menu already exists as a feature, or how it is created and what each meal contains (dishes, ingredients, servings).
- Whether quantities are multiplied when a recipe is repeated several times in the week.
- What happens when a recipe has no ingredients.
- Whether the same ingredient written with a different name or spelling (for example, "tomate" and "tomates") is treated as the same ingredient and its quantities added together.
- What the person sees, and what happens to the existing list, when generation fails because of an unexpected problem (not because of an empty menu).
- Adding items by hand, marking items as bought and emptying the list (sibling story #40).

## Open questions
- When the list is regenerated, if an item already marked as bought is no longer in the menu or its quantity changes, what should happen: should it stay as it is, should the pending quantity be adjusted, or should only what is missing be added again?

## Confirmed decisions
- The shopping list is shared by the whole household. Either of the two people can generate it, and both see the same list.
- Adding items by hand, marking them as bought and emptying the list belong to sibling story #40.
- Success means that the two people no longer calculate by hand what to buy.
- Identical ingredients from different recipes are added together into a single line when the unit is the same. Different units are kept on separate lines, with nothing converted.
- An ingredient without a quantity ("salt to taste") appears only once, without a number.
- The list covers all the recipes of the whole planned week.
- What the household already has in stock is NOT deducted in this story (out of scope).
- Either of the two people can generate the list from the weekly menu, and both see the same shared list.
- If the menu changes after the list is generated, the person regenerates it on request. Items already marked as bought are kept.
- If the menu is empty, the person sees a message saying there is nothing to generate.
- Only one shared list exists, so if both people generate it at the same time, both see the same resulting list.
