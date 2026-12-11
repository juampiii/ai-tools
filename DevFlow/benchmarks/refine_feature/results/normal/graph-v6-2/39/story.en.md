# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Needs refinement

## User story
As a member of the household (the owner or their partner), I want to generate a shopping list with the ingredients of all the recipes in the weekly menu, so that the two of us no longer work out by hand what to buy.

## Context and problem
- Two people (the owner and their partner) share one household and speak Spanish.
- They keep recipes, plan the week's menu and obtain a shopping list from it.
- The list is used on a phone in the supermarket.
- Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Today the two people work out by hand what to buy from the weekly menu.

## Business rules
- Both people in the household can generate the list, with the same permissions.
- The list covers all the recipes of the whole planned week.
- Equal ingredients from different recipes are added up in one line when the unit is the same.
- Equal ingredients with different units stay as separate lines. Nothing is converted.
- An ingredient without quantity (for example "sal al gusto") appears once, without a number.
- If the menu changes after the list was generated, the user regenerates the list on request.
- When the list is regenerated, items already marked as bought are kept as they were.

## Acceptance criteria
### Happy path
- Given a weekly menu with several recipes, when either person of the household generates the list, then the list contains the ingredients of all the recipes of the planned week.
- Given the same ingredient with the same unit in two different recipes, when the list is generated, then it appears in one line with the quantities added up.
- Given the menu changed after the list was generated, when the user requests regeneration, then the list is generated again from the current menu and the items already marked as bought are kept as they were.

### Errors
- Given an empty weekly menu, when the user tries to generate the list, then the user sees a message saying there is nothing to generate.

### Edge cases
- Given the same ingredient with different units in different recipes, when the list is generated, then each unit appears as a separate line and no conversion is made.
- Given an ingredient without quantity (for example "sal al gusto"), when the list is generated, then it appears once, without a number.

## Out of scope
- Deciding whether the same ingredient written slightly differently in two recipes (capitalization, singular/plural) is treated as the same and merged into one line.
- Deciding whether, when a product already marked as bought is still in the menu but the new required quantity is greater than the bought one, the missing difference is added to the list or left as it is.

## Confirmed decisions
- Both people in the household can generate the list, with the same permissions.
- The user can generate a shopping list with the ingredients of all the recipes of the weekly menu.
- Success is: the two people no longer work out by hand what to buy.
- This story only covers generating the list. Managing it (marking, adding, deleting items) belongs to story #40.
- Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number.
- The list covers all the recipes of the whole planned week.
- If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept as they were.
- If the menu is empty, the user sees a message saying there is nothing to generate.
- The handling of manually added items (including their possible removal when regenerating) belongs to sibling story #40 and is not decided here.

## Open questions
- Si una misma receta aparece varias veces en el menú semanal (por ejemplo, en dos días), ¿sus ingredientes se cuentan una vez por cada aparición (se duplican las cantidades) o solo una vez?
