# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a member of a household (the owner or their partner), I want to generate a shopping list from the weekly menu, so that we no longer have to work out by hand what to buy.

## Context and problem
The owner and their partner share one household and speak Spanish. They keep recipes, plan the week's menu and need a shopping list from it. They use the list on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number. Today the two people work out by hand what to buy.

## Business rules
- Both the owner and their partner can generate the household's list.
- The list is a single household list that both people see.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up in one line when the unit is the same.
- Equal ingredients with different units stay as separate lines. Nothing is converted.
- An ingredient without quantity (for example "sal al gusto") appears once, without a number.
- If the menu changes after the list was generated, the list is not updated by itself. The user regenerates it on request.
- When the list is regenerated, items already marked as bought are kept.

## Acceptance criteria
### Happy path
- Given a planned weekly menu with recipes, when the owner or their partner generates the shopping list, then the household list contains the ingredients of every recipe of the whole planned week.
- Given the same ingredient with the same unit in different recipes, when the list is generated, then it appears in one line with the quantities added up.
- Given a list has been generated, when the owner or their partner opens it, then both see the same single household list.

### Errors
- Given the weekly menu is empty, when a user tries to generate the list, then the user sees a message saying there is nothing to generate.

### Edge cases
- Given the same ingredient with different units in different recipes, when the list is generated, then each unit appears as a separate line and no conversion is made.
- Given an ingredient without quantity such as "sal al gusto", when the list is generated, then it appears once, without a number.
- Given the menu changed after the list was generated, when the user requests regeneration, then the list is regenerated from the current menu and items already marked as bought are kept.
- Given the menu changed after the list was generated, when the user does not request regeneration, then the list is not changed.

## Out of scope
- Editing and managing the list, marking items as bought, and adding loose items. This is covered by #40 "Manage the household shopping list".
- Defining when two ingredients from different recipes count as "equal" (exact name versus differences in capitalization, plurals or accents, for example "tomate" and "Tomates").
- Defining how an ingredient that has a quantity in one recipe and none in another is shown (for example "sal" with 1 teaspoon and "sal al gusto").
- Defining whether quantities are added as written in each recipe or adjusted to the planned number of servings or people.
- Defining whether quantities are multiplied when the same recipe appears several times in the week.
- Defining what happens if a recipe in the menu was deleted or modified, or if the menu is only partially planned (days without a recipe).

## Confirmed decisions
- Both the owner and their partner can generate the household's shopping list.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up in one line when the unit is the same. Different units stay as separate lines and nothing is converted.
- An ingredient without quantity ("sal al gusto") appears once, without a number.
- Success is that the two people no longer work out by hand what to buy.
- If the menu is empty, the user sees a message saying there is nothing to generate.
- This story only covers generating the list from the menu. Editing and managing it is left to #40 "Manage the household shopping list".
- If the menu changes after the list was generated, the user regenerates it on request. Items already marked as bought are kept.
- The generated list is a single household list that both people see.
