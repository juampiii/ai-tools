# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a member of the household (the owner or their partner), I want to generate a shopping list from the weekly menu, so that we no longer have to calculate by hand what to buy.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket.

Recipe ingredients have a name, an optional quantity and an optional unit. For example, a line like "sal al gusto" has no number. Today the two people have to work out by hand what to buy from the recipes in the menu. This story covers only generating the list from the menu. Managing the list afterwards belongs to #40, "Manage the household shopping list".

## Business rules
- Both the owner and their partner can generate the shopping list, because they share the same household.
- The shopping list is shared by the whole household. Either person can generate it, and both see the same one.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up into one line when the unit is the same.
- Equal ingredients with different units stay as separate lines. Nothing is converted.
- An ingredient without quantity (for example "sal al gusto") appears once, without a number.
- If the menu changes after the list was generated, the list is not changed automatically. The user regenerates it on request.
- When the list is regenerated, items already marked as bought are kept as they are.

## Acceptance criteria
### Happy path
- Given a planned week with recipes, when the owner or their partner generates the shopping list, then the list contains the ingredients of every recipe of the whole planned week.
- Given the same ingredient with the same unit in several recipes, when the list is generated, then it appears as one line with the quantities added up.
- Given the list has been generated, when the other person of the household opens the shopping list, then they see the same list.
- Given the menu changed after the list was generated, when a user asks to regenerate the list, then the list reflects the current menu.

### Errors
- Given the menu is empty, when a user tries to generate the shopping list, then they see a message saying there is nothing to generate.

### Edge cases
- Given the same ingredient appears with different units in different recipes, when the list is generated, then each unit appears as a separate line and no quantity is converted.
- Given an ingredient without quantity (for example "sal al gusto"), when the list is generated, then it appears once, without a number.
- Given the menu changed after the list was generated, when no one asks to regenerate, then the existing list stays as it was.
- Given items were marked as bought, when the list is regenerated, then those items are kept as they are.

## Out of scope
- Counting a recipe's ingredients each time the same recipe appears several times in the week, multiplying the quantities.
- Behavior when two people generate the list at the same time, including avoiding duplicates or confusion.
- The order or grouping of the list for supermarket use, such as by product type or alphabetical order.
- The criteria for considering two ingredients from different recipes as equal, such as differences in capitalization or plural forms (for example "tomate" and "Tomates").
- What the user sees when a recipe in the menu has no ingredients, whether it is ignored silently or a notice is shown.
- Managing the list after generation (adding, removing or marking products), which belongs to #40, "Manage the household shopping list".

## Confirmed decisions
- Both the owner and their partner can generate the shopping list, because they share the same household.
- Equal ingredients from different recipes are added up into one line when the unit is the same. Different units stay as separate lines, and nothing is converted.
- An ingredient without quantity (for example "sal al gusto") appears once, without a number.
- The list covers every recipe of the whole planned week.
- Success means the two people no longer calculate by hand what to buy.
- This story covers only generating the list from the menu. Managing the list afterwards belongs to #40, "Manage the household shopping list".
- The shopping list is shared by the whole household. Either person can generate it, and both see the same one.
- If the menu changes after the list was generated, the user regenerates it on request. Items already marked as bought are kept.
- If the menu is empty, the user sees a message saying there is nothing to generate.
- Items already marked as bought are kept as they are when the list is regenerated.
