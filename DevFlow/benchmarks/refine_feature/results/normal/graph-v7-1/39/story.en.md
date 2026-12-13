# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Needs refinement

## User story
As a member of the household (the owner or their partner), I want to generate the shopping list from the recipes in the weekly menu, so that the two of us no longer work out by hand what to buy.

## Context and problem
The owner and their partner share one household and speak Spanish. They keep recipes, plan the week's menu and use a shopping list on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit. A line such as "sal al gusto" has no number. Today they work out by hand what to buy from the menu. This story covers generating the list from the menu. It belongs to epic #33, "Shared household meal planning and shopping".

## Business rules
- Both the owner and their partner can generate the household shopping list.
- There is a single current shopping list, shared by the whole household. Both people see the same list.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up into one line when the unit is the same.
- Equal ingredients with different units stay as separate lines. No unit conversion is done.
- An ingredient without a quantity (for example "sal al gusto") appears once, without a number.
- If the menu changes after the list was generated, the list is regenerated only when a user asks for it.
- When the list is regenerated, items already marked as bought are kept.
- If the menu is empty, the user sees a message saying there is nothing to generate.

## Acceptance criteria
### Happy path
- Given a planned week with recipes, when the owner or their partner generates the shopping list, then the list contains the ingredients of every recipe of the whole planned week.
- Given the owner generated the list, when their partner opens the shopping list, then the partner sees the same list.
- Given two recipes in the menu that use the same ingredient with the same unit, when the list is generated, then that ingredient appears in one line with the quantities added up.

### Errors
- Given an empty weekly menu, when a user tries to generate the list, then the user sees a message saying there is nothing to generate.

### Edge cases
- Given two recipes that use the same ingredient with different units, when the list is generated, then each unit appears as a separate line and no quantity is converted.
- Given an ingredient without quantity (for example "sal al gusto"), when the list is generated, then it appears once, without a number.
- Given a list already generated and a menu that has since changed, when a user asks to regenerate the list, then the list is regenerated and the items already marked as bought are kept.
- Given a list already generated and a menu that has since changed, when nobody asks to regenerate, then the current list is not changed automatically.

## Out of scope
- Unifying ingredients that are written differently but are the same (capitalization, plural, "tomate" and "tomates").
- Handling failures other than an empty menu (for example a deleted recipe in the menu, a recipe without ingredients or a service failure).
- How the list is ordered or grouped for use on a phone in the supermarket (alphabetical, by section or by recipe).
- Choosing which week is used when generating the list.
- What happens to manually added items when the list is regenerated.
- Whether the ingredients of a recipe planned several times in the week are counted each time it appears.
- Subtracting what the household already has at home.
- Adding items by hand, marking items as bought and clearing the list (these belong to sibling story #40).

## Confirmed decisions
- Both the owner and their partner can generate the household shopping list.
- The list covers every recipe of the whole planned week.
- Success is that the two people no longer work out by hand what to buy.
- What the household already has at home is not subtracted in this story (out of scope).
- Adding items by hand, marking as bought and clearing the list belong to sibling story #40.
- Equal ingredients from different recipes are added up in one line when the unit is the same. Different units stay as separate lines and nothing is converted.
- An ingredient without quantity ("sal al gusto") appears once, without a number.
- If the menu changes after the list was generated, the user regenerates it on request. Items already marked as bought are kept.
- If the menu is empty, the user sees a message saying there is nothing to generate.
- The shopping list is shared by the whole household. Either person can generate it, and both see the same list.
- There is a single current list, shared by the whole household.

## Open questions
- Cuando un mismo ingrediente aparece con cantidad en una receta y sin cantidad en otra (por ejemplo, «sal» con 1 cucharadita y «sal al gusto»), ¿cómo debe quedar en la lista: una sola línea con la cantidad, o dos líneas (una con cantidad y otra sin ella)?
