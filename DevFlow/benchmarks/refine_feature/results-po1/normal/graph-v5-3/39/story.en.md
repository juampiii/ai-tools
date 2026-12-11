# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to generate a shopping list from the planned weekly menu, so that we no longer have to calculate by hand what to buy.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Recipe ingredients have a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number.

Today the two people have to calculate by hand what to buy for the week's menu. This story covers only generating the list from the weekly menu. Adding items by hand, marking items as bought and clearing the list belong to #40, "Manage the household shopping list".

## Business rules
- Both people in the household can generate the shopping list.
- The list is shared. Both people see the same list.
- The list includes the ingredients of all the recipes in the planned week.
- If two recipes use the same ingredient with the same unit, it appears on a single line with the quantities added together.
- If two recipes use the same ingredient with different units, it appears on separate lines. No unit conversion is done.
- Ingredients without a quantity appear once, without a number.
- If the same ingredient has a quantity in one recipe and none in another (for example, salt), it appears once, without a numeric quantity.
- If the menu changes afterwards, the list is regenerated on request.
- When the list is regenerated, items already marked as bought are kept as they are. This holds even if their quantity has changed or their ingredient is no longer in the menu.

## Acceptance criteria
### Happy path
- Given a planned weekly menu with recipes, when either person generates the shopping list, then the list contains the ingredients of all the recipes in the week.
- Given the list has been generated, when the other person of the household opens it, then they see the same list.
- Given two recipes in the menu use the same ingredient with the same unit, when the list is generated, then that ingredient appears on one line with the summed quantity.
- Given the menu has changed after the list was generated, when a person requests regeneration, then the list is regenerated from the current menu.

### Edge cases
- Given the weekly menu is empty, when a person tries to generate the list, then they see a message saying there is nothing to generate.
- Given two recipes use the same ingredient with different units, when the list is generated, then the ingredient appears on separate lines, one per unit, with no conversion.
- Given an ingredient has no quantity, when the list is generated, then it appears once, without a number.
- Given an ingredient has a quantity in one recipe and none in another, when the list is generated, then it appears once, without a numeric quantity.
- Given items were marked as bought and the menu then changes, when the list is regenerated, then the bought items are kept as they are, even if their quantity changed or their ingredient is no longer in the menu.

## Out of scope
- Choosing which menu the list is generated from: whether it is always the current week or the person can choose the week.
- What happens on regeneration to unmarked items that are no longer needed because the ingredient left the menu: whether they are removed or kept.
- Whether the ingredients of a recipe that appears several times in the week's menu are summed for each appearance.
- Whether the same ingredient written differently in two recipes (capitalization, plural, etc.) counts as the same ingredient and is summed on one line, or counts as different ingredients.

## Confirmed decisions
- Both people in the household can generate the shopping list, and both see the same one.
- The list includes the ingredients of all the recipes in the planned week. If two recipes use the same ingredient with the same unit, it appears on a single summed line. If the units differ, it appears on separate lines, with no conversion. Ingredients without a quantity appear once, without a number.
- The benefit is that the two people stop calculating by hand what to buy. Carrying the list on the phone is out of scope for now.
- The feature is considered successful if the two people no longer have to calculate by hand what to buy. If the menu is empty, they must see a message saying there is nothing to generate.
- The story covers only generating the list from the weekly menu. If the menu changes afterwards, the list is regenerated on request, and items already marked as bought are kept. Adding items by hand, marking items as bought and clearing the list belong to story #40.
- Items already marked as bought are kept as they are, even if their quantity changes or their ingredient is no longer in the menu. How to show the difference if the new quantity is higher is out of scope for now.
- When the same ingredient appears with a quantity in one recipe and without one in another (for example, salt), it appears only once, without a numeric quantity. How it is shown if another recipe does give it a quantity is out of scope for now.
- The list is shared: both people see the same one, and identical ingredients with the same unit appear on a single line. What happens if both generate it at the same time is out of scope for now.
