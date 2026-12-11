# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a person in the household (the owner or their partner), I want to generate a shopping list from the weekly menu, so that the two of us no longer work out by hand what to buy.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. Recipe ingredients have a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number. Today the two people work out by hand what to buy from the menu. This story covers only obtaining the list from the menu. Managing the list belongs to #40.

## Business rules
- Either person in the household can generate the shopping list.
- The household has a single shared shopping list. Both people see the same one.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up in one line when the unit is the same.
- Ingredients with different units stay as separate lines. Nothing is converted.
- An ingredient without quantity (for example "sal al gusto") appears once, without a number.
- An already generated list stays as it was, even if the menu or a recipe changes or a recipe is deleted. It is updated only when one of the two people regenerates it.
- When the user regenerates the list, items already marked as bought are kept.

## Acceptance criteria
### Happy path
- Given a weekly menu with planned recipes, when either person generates the shopping list, then the household's shared list contains the ingredients of every recipe of the whole week.
- Given two recipes in the week that share an ingredient with the same unit, when the list is generated, then that ingredient appears in one line with the quantities added up.
- Given one person generated the list, when the other person opens the household's list, then they see the same list.
- Given a list was generated and the menu has since changed, when either person regenerates the list, then the list reflects the updated menu and items already marked as bought are kept.

### Errors
- Given the weekly menu is empty, when a person tries to generate the list, then they see a message saying there is nothing to generate.

### Edge cases
- Given the same ingredient appears in different recipes with different units, when the list is generated, then each unit appears as a separate line and no quantities are converted.
- Given an ingredient without quantity (for example "sal al gusto"), when the list is generated, then it appears once, without a number.
- Given a list was already generated, when a recipe is modified or deleted afterwards, then the existing list stays unchanged until one of the two people regenerates it.

## Out of scope
- Adding items by hand, marking items as bought and clearing the list (sibling story #40, "Manage the household shopping list").
- Consulting the generated list from the phone in the supermarket.
- Where and how the person sees the generated list, including a basic display of it.
- Whether quantities are multiplied when the same recipe appears several times in the week.
- How an ingredient appears when it has a quantity in one recipe and none in another (for example "2 tomates" and "tomate al gusto").
- Whether ingredients whose name is written differently ("Tomate" and "tomates") or whose unit is written differently ("g" and "gramos") are treated as equal and added up.
- Whether the previous list is kept, deleted or replaced when a new week starts.
- What the person sees, and what happens to the previous list, if generation fails.
- What happens with menu days without recipes and with recipes that have no ingredients.

## Confirmed decisions
- Either person in the household can generate the shopping list.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up in one line when the unit is the same. Different units stay as separate lines and nothing is converted.
- An ingredient without quantity ("sal al gusto") appears once, without a number.
- If the menu changes after the list was generated, the user regenerates it on request. Items already marked as bought are kept.
- Success is that the two people no longer work out by hand what to buy.
- This story covers only obtaining the list from the menu. Managing the list stays in #40.
- The household has a single shared shopping list. Either person can generate it and both see the same one.
- Adding items by hand, marking as bought and clearing the list belong to sibling story #40.
- An already generated list stays as it was and is updated only when one of the two people regenerates it.
- If the menu is empty, the user sees a message saying there is nothing to generate.
