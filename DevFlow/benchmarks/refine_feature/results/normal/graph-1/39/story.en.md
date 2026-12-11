# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a member of a household that plans its meals together, I want to generate a shopping list from the weekly menu, so that I know what to buy for the week's recipes without compiling it by hand.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. They use the list on a phone in the supermarket.

Each recipe ingredient has a name, an optional quantity and an optional unit. For example, a line like "sal al gusto" has no number. Without this feature, the household would have to go through every recipe in the menu and collect the ingredients themselves.

## Business rules
- The shopping list is generated from the ingredients of the recipes in the weekly menu.
- An ingredient without quantity or unit (for example, "sal al gusto") is included in the list as it is, without a quantity. It is not omitted.
- When the same ingredient appears in several recipes with the same unit, the list shows one line with the quantities added together.
- When the same ingredient appears with different units (for example, grams and tablespoons), the list shows separate lines. No unit conversion is done.
- An ingredient without quantity appears only once, without a number.
- If the weekly menu is empty, the user sees a message saying there is nothing to generate.
- If the menu changes after the list has been generated, the user can generate the list again whenever they ask.
- When the list is generated again, products already marked as purchased are kept.

## Acceptance criteria
### Happy path
- Given a weekly menu with recipes whose ingredients have quantities and units, when the user generates the shopping list, then the list shows the ingredients of those recipes.
- Given the same ingredient appears in two recipes of the menu with the same unit, when the user generates the list, then it shows a single line with the quantities added together.
- Given an ingredient without quantity or unit (for example, "sal al gusto") is in a recipe of the menu, when the user generates the list, then the ingredient appears in the list without a quantity.

### Errors
- Given the weekly menu is empty, when the user tries to generate the shopping list, then the user sees a message saying there is nothing to generate.

### Edge cases
- Given the same ingredient appears in several recipes with different units (for example, grams and tablespoons), when the user generates the list, then each unit appears on its own line and no quantities are converted or added across units.
- Given the same ingredient without quantity appears in several recipes, when the user generates the list, then it appears only once, without a number.
- Given the menu changed after the list was generated, when the user asks to generate the list again, then the list is generated again.
- Given some products were already marked as purchased, when the user generates the list again after a menu change, then those products remain marked as purchased.

## Out of scope
- Excluding or subtracting what the household already has at home. Whether the list does this or includes all menu ingredients is not decided.
- How the generation treats an existing shopping list that already has products (adding to it, replacing it or creating a new list).
- How to show an ingredient that appears with a quantity in one recipe and without a quantity in another (one line with the quantity, or one line with and one without).
- The criteria for deciding that two ingredients are "the same" so they can be added together (for example, "Tomate" and "tomate", or "tomate" and "tomates").
- What happens with meals in the menu that have no recipe.
- What happens when the list is generated again with products not marked as purchased that no longer match the menu, or with quantity changes.
- What happens to products marked as purchased whose ingredient is no longer in the menu or whose quantity changes.

## Confirmed decisions
- Ingredients without quantity or unit (such as "sal al gusto") appear in the list as they are, without a quantity, instead of being omitted.
- If the same ingredient appears in several recipes with the same unit, it is shown on a single line with the quantities added together.
- If the units differ, the ingredient is shown on separate lines, without conversion.
- An ingredient without quantity (for example, "sal al gusto") appears only once, without a number.
- If the weekly menu is empty, the user sees a message saying there is nothing to generate.
- If the menu changes after the list is generated, the user can generate it again whenever they ask.
- Products already marked as purchased are kept when the list is generated again.
