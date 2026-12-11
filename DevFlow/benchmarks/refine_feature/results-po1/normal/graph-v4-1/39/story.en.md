# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a member of a two-person household, I want to generate a shared shopping list from the recipes in the planned weekly menu, so that we both stop calculating by hand what we need to buy.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number). Today they have to work out by hand what to buy from the menu.

## Business rules
- Either person in the household can generate the shopping list, and both see the same shared list.
- Generation gathers the ingredients of all the recipes of the planned week into a single list.
- Identical ingredients with the same unit are added together into one line.
- Identical ingredients with different units stay on separate lines, with no unit conversion.
- An ingredient without a quantity (e.g. "sal al gusto") appears once, without a number.
- If the menu changes afterwards, the list is regenerated on request.
- On regeneration, products already marked as purchased are kept.
- A product marked as purchased stays in the list, as purchased, even if its recipe is no longer in the menu.

## Acceptance criteria
### Happy path
- Given a planned week with recipes, when either person of the household generates the shopping list, then a single shared list is created that includes all the ingredients of the recipes of that week.
- Given the same ingredient with the same unit in several recipes, when the list is generated, then their quantities are added together in one line.
- Given the same ingredient with different units, when the list is generated, then each unit appears on its own line, without conversion.
- Given an ingredient without a quantity (e.g. "sal al gusto"), when the list is generated, then it appears once, without a number.
- Given a generated list, when one person generates it, then the other person sees the same shared list.
- Given the menu has changed after generating the list, when a person requests regeneration, then the list is regenerated from the current menu and products already marked as purchased are kept.

### Errors
- Given an empty menu, when a person tries to generate the list, then a message is shown saying there is nothing to generate.

### Edge cases
- Given a product marked as purchased whose recipe was removed from the menu, when the list is regenerated, then the product stays in the list, marked as purchased.

## Out of scope
- Which specific week is used (current, next or chosen) is out of scope for now.
- Adding products by hand, marking products as purchased and emptying the list (story #40).
- Subtracting what the household already has at home.
- Whether products added by hand are kept when the list is regenerated after a menu change.
- Whether a product already purchased is considered fully purchased or shows the additional quantity as pending when the menu change requires more of it.
- What is shown when the same ingredient appears with a quantity in one recipe and without one in another (e.g. "2 cdas de sal" and "sal al gusto").
- Whether the ingredients of a recipe planned on several days of the week are added once per appearance in the menu.

## Confirmed decisions
- Either person of the household can generate the shopping list, and both see the same shared list.
- Generation gathers into a single list the ingredients of all the recipes of the planned week.
- Identical ingredients with the same unit are added into one line; different units stay on separate lines, without conversion.
- An ingredient without a quantity (e.g. "sal al gusto") appears once, without a number.
- If the menu changes later, the list is regenerated on request, and products already marked as purchased are kept.
- The benefit sought is that the two people stop calculating by hand what to buy.
- The feature is judged correct if the shared list includes all the ingredients of the recipes of the planned week, adds quantities of the same unit and shows ingredients without quantity only once.
- If the menu is empty, a message must appear saying there is nothing to generate.
- This story covers only generating the list from the weekly menu; adding products by hand, marking them as purchased and emptying the list belong to story #40; subtracting what is already at home is out of this story.
- A product marked as purchased stays in the list, as purchased, even if its recipe is no longer in the menu.
