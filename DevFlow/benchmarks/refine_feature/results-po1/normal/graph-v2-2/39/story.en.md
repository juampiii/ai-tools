# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a person in a shared household, I want to generate a shopping list from the weekly menu, so that my partner and I stop calculating by hand what we need to buy.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number. Today the two people have to work out by hand what to buy from the menu. This story covers only generating the list from the menu. Managing the list afterwards belongs to #40.

## Business rules
- Either of the two people in the household can generate the shopping list.
- The list is shared, so both people see the same list.
- Generating the list creates a shopping list with the ingredients of all the recipes in the planned week.
- Identical ingredients with the same unit are added together into a single line.
- Identical ingredients with different units appear on separate lines, with no unit conversion.
- Ingredients without a quantity, such as "sal al gusto", appear once and without a number.
- If the menu changes, the list is regenerated on request.
- When the list is regenerated, items already marked as purchased are kept.
- If the menu is empty, a message says there is nothing to generate.

## Acceptance criteria
### Happy path
- Given a planned week with recipes, when either person of the household generates the shopping list, then a shopping list is created with the ingredients of all the recipes of that week.
- Given the list has been generated, when the other person of the household opens it, then they see the same list.
- Given two recipes include the same ingredient with the same unit, when the list is generated, then the ingredient appears on a single line with the quantities added together.

### Errors
- Given the weekly menu is empty, when a person generates the shopping list, then a message is shown saying there is nothing to generate.

### Edge cases
- Given the same ingredient appears with different units in different recipes, when the list is generated, then it appears on separate lines, one per unit, with no conversion.
- Given an ingredient has no quantity (for example "sal al gusto"), when the list is generated, then it appears once and without a number.
- Given the menu has changed after the list was generated, when a person requests regeneration, then the list is regenerated from the current menu.
- Given some items are marked as purchased, when the list is regenerated, then those items are kept.

## Out of scope
- Deciding when two ingredients count as "the same" so they are added into one line (exact name match, or differences in capitalization, singular/plural and accents, such as "tomate" and "Tomates").
- Deciding whether the same ingredient with a quantity in one recipe and without one in another (for example "sal 5 g" and "sal al gusto") appears on one line or two.
- Deciding what happens on regeneration to lines that do not come from the menu, such as lines added by hand (kept or replaced).
- Adding items, marking items as purchased and emptying the list (belongs to #40).
- Subtracting what is already at home, for now.
- Several planned weeks, for now.
- What happens to a purchased item when its quantity changes in the menu or when it is no longer in the menu, for now.

## Confirmed decisions
- Either of the two people in the household can generate the shopping list. Both see the same list, because it is shared.
- Generating the list creates a shopping list with the ingredients of all the recipes of the planned week. Identical ingredients with the same unit are added into one line. Different units appear on separate lines, without conversion. Ingredients without a quantity, such as "sal al gusto", appear once and without a number. If the menu changes, the list is regenerated on request and items already marked as purchased are kept. If the menu is empty, a message says there is nothing to generate.
- The goal is that the two people stop calculating by hand what to buy.
- This story covers only generating the list from the menu. Adding, marking as purchased or emptying the list belongs to #40. Subtracting what is already at home is out of scope for now.
- The list covers all the recipes of the complete planned week. Several planned weeks are out of scope for now.
- Items already marked as purchased are kept when the list is regenerated. What happens if their quantity changes or they are no longer in the menu is out of scope for now.
