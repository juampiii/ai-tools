# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a member of the household, I want to generate a shared shopping list from the weekly menu, so that both of us stop calculating by hand what to buy.

## Context and problem
Today the two people in the household work out by hand what to buy for the planned weekly menu. The shopping list is shared by the whole household: either person can generate it, and both see the same list. The list covers all the recipes of the whole planned week.

## Business rules
- The shopping list is shared by the whole household. Either of the two people can generate it, and both see the same list.
- The list covers all the recipes of the whole planned week.
- The same ingredient from different recipes is added up into a single line when the unit is the same.
- The same ingredient with different units is shown as separate lines, with no conversion.
- An ingredient without a quantity (e.g. "salt to taste") appears only once, without a number.
- If the menu changes after the list is generated, the user regenerates the list on their own request. The list is not updated automatically.
- Products already marked as purchased are kept as purchased in the regenerated list.

## Acceptance criteria
### Happy path
- Given a planned weekly menu with recipes, when either person generates the shopping list, then the list includes the ingredients of all the recipes of the whole planned week.
- Given the list has been generated, when the other person opens it, then they see the same list.
- Given the same ingredient appears in different recipes with the same unit, when the list is generated, then it appears as a single line with the quantities added up.
- Given the same ingredient appears in different recipes with different units, when the list is generated, then it appears as separate lines, one per unit, with no conversion.
- Given an ingredient has no quantity (e.g. "salt to taste"), when the list is generated, then it appears only once, without a number.
- Given a list was generated and the menu has since changed, when the user regenerates the list, then the list reflects the changed menu.
- Given some products are marked as purchased, when the user regenerates the list, then those products are kept as purchased in the regenerated list.

### Errors
- Given the weekly menu is empty, when the user tries to generate the list, then they see a message saying there is nothing to generate.

### Edge cases
- Given a product marked as purchased is no longer in the menu because its recipe was removed, when the list is regenerated, then it is kept as purchased in the regenerated list.

## Out of scope
- Subtracting what the household already has at home.
- Adding products manually, marking them as purchased and clearing the list (sibling story #40).
- Which week counts as "the planned week" and from which day it is counted.
- Handling of menu meals that have no ingredients defined (ignoring them, warning the user or blocking generation).
- What the user sees and can do next when the list cannot be generated because of a failure.
- Whether the ingredients of a recipe that appears several times in the same week are added up each time.
- Whether the same ingredient written with slightly different names (e.g. "tomate" and "tomates") appears on one line or on separate lines.
- The result when both people generate or regenerate the list at the same time.
- Whether regenerating the list replaces the previous list or keeps it for consultation.

## Confirmed decisions
- The shopping list is shared by the whole household; either of the two people can generate it and both see the same list.
- The list covers all the recipes of the whole planned week.
- The success criterion is that the two people stop calculating by hand what to buy.
- The same ingredient from different recipes is added up into a single line when the unit is the same; different units are shown as separate lines, with no conversion.
- An ingredient without a quantity (e.g. "salt to taste") appears only once, without a number.
- If the menu changes after the list is generated, the user regenerates it on their own request; products already marked as purchased are kept.
- If the weekly menu is empty, the user sees a message saying there is nothing to generate.
- Products already marked as purchased are kept as purchased in the regenerated list.
- Subtracting what the household already has at home is outside this story.
- Adding products manually, marking them as purchased and clearing the list belong to sibling story #40.
