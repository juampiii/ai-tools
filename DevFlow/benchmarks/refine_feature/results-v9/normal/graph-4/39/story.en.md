# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Needs refinement

## User story
As a member of the household (the owner or their partner), I want to generate a shopping list from the weekly menu, so that we no longer work out by hand what to buy.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and need a shopping list from it. The list is used on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number. Today the two people work out by hand what to buy. This item covers only generating the list from the menu. Managing the list is covered by #40.

## Business rules
- Both people in the household, the owner and their partner, can generate the shopping list.
- The shopping list is shared by the whole household. Both people see the same list.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up in one line when the unit is the same.
- Ingredients with different units stay as separate lines. Nothing is converted.
- An ingredient without a quantity (for example "sal al gusto") appears once, without a number.
- The list does not update itself when the menu changes. The user regenerates it when they want to.
- When the list is regenerated, products already marked as purchased are kept.

## Acceptance criteria
### Happy path
- Given a weekly menu with planned recipes, when either person generates the shopping list, then the list contains the ingredients of every recipe of the whole planned week.
- Given the same ingredient with the same unit in two recipes of the week, when the list is generated, then it appears in one line with the quantities added up.
- Given the same ingredient with different units in different recipes, when the list is generated, then it appears as separate lines, one per unit, with no conversion.
- Given an ingredient without a quantity, such as "sal al gusto", when the list is generated, then it appears once, without a number.
- Given one person has generated the list, when the other person opens the shopping list, then they see the same list.
- Given a list was generated and the menu has since changed, when a person regenerates the list, then the list is rebuilt from the changed menu and the products already marked as purchased are kept.

### Errors
- Given the menu is empty, when a person tries to generate the list, then they see a message saying there is nothing to generate.

### Edge cases
- Given the menu changes after the list was generated, when nobody regenerates the list, then the list stays as it was.

## Out of scope
- Editing the list, marking products as purchased, adding products by hand and emptying the list (covered by #40).
- What the person sees once the list is generated: whether it appears directly on screen, in what order, and what data each line shows (name, quantity and unit).
- The criteria for deciding when two ingredients are the same, such as ignoring uppercase, plurals and accents (for example "tomate" and "Tomates").
- How a recipe that appears several times in the week is handled, how a partially planned menu is handled, and how a recipe without ingredients is handled.
- What the person sees when the list cannot be generated for reasons other than an empty menu (for example a recipe in the menu that no longer exists, or a generation failure), and what happens if both people generate the list at the same time.
- How the same ingredient is shown when it has a quantity in one recipe and none in another (for example "2 cebollas" and "cebolla al gusto").
- Generating the list for a week other than the current one (for example next week).

## Confirmed decisions
- Both people in the household, the owner and their partner, can generate the shopping list.
- Equal ingredients from different recipes are added up in one line when the unit is the same. Different units stay as separate lines and nothing is converted.
- An ingredient without a quantity ("sal al gusto") appears once, without a number.
- The list covers every recipe of the whole planned week.
- The shopping list is shared by the whole household. Either person can generate it and both see the same one.
- Success is that the two people no longer work out by hand what to buy.
- If the menu is empty, the user sees a message saying there is nothing to generate.
- This item covers only generating the list from the menu. Managing the list stays in #40.
- If the menu changes after the list is generated, the user regenerates it when they ask for it. The list does not update itself. Products already marked as purchased are kept.
- Adding products by hand, marking products as purchased and emptying the list belong to the sibling story #40.

## Open questions
- How long is the list generated for a week kept? Is it deleted or replaced automatically when that week ends, or does it stay until someone changes it?
- When the list is regenerated, what happens to products that someone added by hand? Are they kept, like those marked as purchased, or are they lost? And if an already purchased product changes quantity or disappears from the menu, what is shown?
