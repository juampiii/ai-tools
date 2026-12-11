# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a person in a shared household, I want to generate the shopping list from the weekly menu, so that neither of us has to work out by hand what needs to be bought.

## Context and problem
Two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and need a shopping list from it. Today they have to calculate by hand what to buy. This story covers generating the list from the weekly menu, and regenerating it when the menu changes. Recipe ingredients have a name, an optional quantity and an optional unit. For example, "sal al gusto" has no number. This work belongs to epic #33, "Shared household meal planning and shopping".

## Business rules
- Either of the two people in the household can generate the shopping list.
- Both people see the same list.
- The list contains the ingredients of all the recipes in the week's menu.
- Equal ingredients with the same unit are added together into one line.
- Equal ingredients with different units stay on separate lines. No unit conversion is done.
- An ingredient without a quantity appears once, without a number.
- If the menu is empty, a message says there is nothing to generate.
- When the menu changes, the list can be regenerated. Products already marked as bought stay marked.

## Acceptance criteria
### Happy path
- Given a weekly menu with recipes, when either person generates the shopping list, then the list contains the ingredients of all the recipes in the menu.
- Given the list has been generated, when the other person opens it, then they see the same list.
- Given two recipes in the menu include the same ingredient with the same unit, when the list is generated, then that ingredient appears on one line with the quantities added together.
- Given the menu has products already marked as bought on the list and the menu then changes, when the list is regenerated, then the products already marked as bought remain marked as bought.

### Errors
- Given the weekly menu is empty, when a person tries to generate the list, then a message says there is nothing to generate.

### Edge cases
- Given the same ingredient appears in the menu with different units (for example grams and a tablespoon), when the list is generated, then it appears on separate lines and no conversion is done.
- Given an ingredient has no quantity (for example "sal al gusto"), when the list is generated, then it appears once, without a number.

## Out of scope
- Subtracting what is already at home.
- Adding products by hand, marking them as bought and emptying the list. These belong to story #40.
- Viewing the list on the phone in the supermarket, for now.
- An ingredient that has a quantity in one recipe and no quantity in another (for example "sal al gusto" and "1 cucharadita de sal").
- What happens to a product already marked as bought when more quantity is now needed, or when it is no longer in the menu.
- Whether the ingredients of a recipe that appears several times in the week's menu are added once for each appearance.
- Whether list quantities are adjusted to the number of people or servings planned, or used as they come in the recipe.
- When two ingredients count as "equal" for adding them on one line (for example "Tomate" and "tomates", or with and without accents or capital letters).

## Confirmed decisions
- Either of the two people in the household can generate the shopping list, and both see the same list.
- The person generates the shopping list with the ingredients of all the recipes in the week's menu. Equal ingredients are added on one line if the unit is the same. Otherwise they stay on separate lines, with no conversion. Ingredients without a quantity appear once, without a number. If the menu is empty, a message says there is nothing to generate.
- The benefit is that both people stop calculating by hand what to buy. Viewing the list on the phone in the supermarket is out of scope for now.
- In scope: generating the list from the weekly menu, and regenerating it when the menu changes while keeping products already marked as bought. Out of scope for now: subtracting what is already at home, and adding products by hand, marking them as bought and emptying the list (story #40).
- An ingredient without a quantity (for example "sal al gusto") appears only once, without a number. The mixed case, with a quantity in another recipe, is out of scope for now.
- Products already marked as bought are kept when the list is regenerated. What happens if more quantity is now needed, or if the product is no longer in the menu, is out of scope for now.
