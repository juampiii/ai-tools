# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Needs refinement

## User story
As a member of the household, I want to generate a shopping list from the weekly menu, so that the two of us no longer work out by hand what to buy.

## Context and problem
The household plans a weekly menu, and today the two people work out by hand what to buy. The shopping list is shared by the whole household: either person can generate it and both see the same one. The household has a single active list, shared by both people.

## Business rules
- The household has a single active shopping list, shared by both people.
- Either person can generate the list, and both see the same one.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up in one line when the unit is the same.
- Different units stay as separate lines; nothing is converted.
- An ingredient without quantity (e.g. "salt to taste") appears once, without a number.
- If the menu changes after the list was generated, the user regenerates it on request.
- When the list is regenerated, items already marked as bought are kept.

## Acceptance criteria
### Happy path
- Given a planned weekly menu with recipes, when either person generates the shopping list, then the household's shared list contains the ingredients of every recipe of the whole week, and both people see the same list.
- Given the same ingredient with the same unit appears in several recipes, when the list is generated, then it appears in one line with the quantities added up.
- Given the menu changed after the list was generated, when the user requests regeneration, then the list is regenerated and items already marked as bought are kept.

### Errors
- Given the weekly menu is empty, when the user tries to generate the list, then the user sees a message saying there is nothing to generate.

### Edge cases
- Given the same ingredient appears with different units, when the list is generated, then each unit appears as a separate line and nothing is converted.
- Given an ingredient has no quantity, when the list is generated, then it appears once, without a number.

## Out of scope
- What the household already has at home is not subtracted from the list.
- Adding items by hand, marking items as bought and clearing the list (sibling story #40).
- What happens to the list when the week ends.
- What happens with menu meals that have no ingredients defined (whether they are skipped or the user is told which ones).
- What the user sees if generation fails, and what happens to the existing list.
- The result when two people generate or regenerate the list at the same time.
- Whether the same ingredient with slightly different names (capitalization, plural) is counted as the same ingredient.
- What happens to items added by hand when the list is regenerated.

## Open questions
- From where does each person request the list, what do they see when it finishes generating, and can they consult the already generated list later without regenerating it?

## Confirmed decisions
- The shopping list is shared by the whole household; either person can generate it and both see the same one.
- Adding items by hand, marking as bought and clearing the list belong to the sibling story #40.
- Success is: the two people no longer work out by hand what to buy.
- What the household already has at home is NOT subtracted in this story (out of scope).
- Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted.
- An ingredient without quantity ("salt to taste") appears once, without a number.
- The list covers every recipe of the whole planned week.
- If the menu changes after the list was generated, the user regenerates it on request; items already marked as bought are kept.
- If the menu is empty, the user sees a message saying there is nothing to generate.
- The household has a single active list, shared, that both people see.
