# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Needs refinement

## User story
As a member of the household, I want to generate a shopping list from the weekly menu, so that we no longer have to work out by hand what to buy.

## Context and problem
The two people in the household plan a weekly menu and currently work out by hand what to buy. The goal is that the shopping list is generated automatically from the menu. The list is shared by the whole household: either person can generate it, and both see the same one.

## Business rules
- The shopping list is shared by the whole household. Either person can generate it, and both see the same list.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up in one line when the unit is the same.
- Equal ingredients with different units stay as separate lines. Nothing is converted.
- An ingredient without quantity (for example, "salt to taste") appears once, without a number.
- If the menu changes after the list was generated, the user regenerates the list on request.
- Items already marked as bought are kept when the list is regenerated.

## Acceptance criteria
### Happy path
- Given a planned week with recipes, when either person of the household generates the shopping list, then the list shows the ingredients of every recipe of the week.
- Given a generated shopping list, when the other person of the household opens it, then they see the same list.
- Given a list generated earlier and a menu that has since changed, when the user requests regeneration, then the list is generated again from the current menu.

### Errors
- Given an empty weekly menu, when the user tries to generate the shopping list, then a message says there is nothing to generate.

### Edge cases
- Given the same ingredient with the same unit in different recipes, when the list is generated, then it appears as one line with the quantities added up.
- Given the same ingredient with different units in different recipes, when the list is generated, then it appears as separate lines, one per unit, with no conversion.
- Given an ingredient without quantity ("salt to taste"), when the list is generated, then it appears once, without a number.
- Given items already marked as bought, when the user regenerates the list after a menu change, then those items are kept.
- Given both people generate or regenerate the list, then both see the same shared household list.

## Out of scope
- What happens to the shopping list when the week ends (whether it is deleted, kept as history or replaced when the next week's list is generated).
- What the user sees when a meal in the menu has no ingredients defined (whether it is skipped silently, the list is generated with a warning about the missing meals, or the list is not generated).
- Subtracting what the household already has at home.
- Adding items by hand, marking items as bought and clearing the list (these belong to the sibling story #40).

## Confirmed decisions
- The shopping list is shared by the whole household. Either person can generate it, and both see the same one.
- Adding items by hand, marking as bought and clearing the list belong to the sibling story #40.
- Success is: the two people no longer work out by hand what to buy.
- Equal ingredients from different recipes are added up in one line when the unit is the same. Different units stay as separate lines, and nothing is converted.
- An ingredient without quantity ("salt to taste") appears once, without a number.
- The list covers every recipe of the whole planned week.
- What the household already has at home is not subtracted in this story.
- If the menu changes after the list was generated, the user regenerates it on request. Items already marked as bought are kept.
- If the menu is empty, the user sees a message saying there is nothing to generate.

## Open questions
- When the list is regenerated after the menu changes, what happens to unbought products that are no longer in the menu and to those whose quantity has changed: are they removed, kept or adjusted to the new quantity?
