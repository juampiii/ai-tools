# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Needs refinement

## User story
As a member of a household (the owner or their partner), I want to generate a shopping list from the weekly menu, so that the two of us no longer work out by hand what to buy.

## Context and problem
- Two people (the owner and their partner) share one household and speak Spanish.
- They keep recipes, plan the week's menu and obtain a shopping list from it.
- The list is used on a phone in the supermarket.
- Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Today the two people work out by hand what to buy from the weekly menu.

## Business rules
- Both people in the household can generate the list, with the same permissions.
- The shopping list is single and shared by the whole household: both people see the same list.
- The list covers every recipe of the whole planned week.
- Equal ingredients from different recipes are added up in one line when the unit is the same.
- Different units stay as separate lines; nothing is converted.
- An ingredient without quantity (such as "sal al gusto") appears once, without a number.
- If the menu changes after the list is generated, the list is regenerated only when a person requests it.
- Products already marked as bought are kept when the list is regenerated.

## Acceptance criteria
### Happy path
- Given a planned weekly menu with recipes, when either person of the household generates the shopping list, then the household's shared list contains the ingredients of every recipe of the whole planned week.
- Given the same ingredient with the same unit in several recipes, when the list is generated, then it appears as one line with the quantities added up.
- Given the same ingredient with different units in different recipes, when the list is generated, then each unit appears as a separate line and nothing is converted.
- Given an ingredient without quantity, such as "sal al gusto", when the list is generated, then it appears once, without a number.
- Given a list was generated and the menu has changed, when a person requests regeneration, then the list is regenerated and the products already marked as bought are kept.
- Given one person generated the list, when the other person of the household opens it, then they see the same list.

### Errors
- Given the weekly menu is empty, when a person asks to generate the list, then they see a message saying there is nothing to generate.

### Edge cases
- Given a list was generated and the menu changes afterwards, when nobody requests regeneration, then the list does not change.

## Out of scope
- Choosing which week of the menu is used (always the current week or another week chosen by the person).
- The detailed steps of the user: where generation is requested from, what is shown at the end, and immediate use of the list on the phone in the supermarket.
- Handling of a recipe without ingredients, of the same ingredient with quantity in one recipe and without it in another, and of a recipe deleted or modified after being planned.
- Treatment of the same ingredient written differently in different recipes (upper or lower case, singular or plural, synonyms).
- Whether a recipe that appears several times in the weekly menu counts its ingredients each time or only once.
- Any order or grouping of the list when displayed (for example alphabetical or by supermarket section).
- Adding items by hand, marking items as bought and clearing the list (sibling story #40).

## Open questions
- When the list is regenerated, what happens to the products that are not marked as bought and to the ones added by hand: are they replaced by those of the current menu or are they kept? And if a product already marked as bought appears again in the menu with a different quantity, how should it appear?

## Confirmed decisions
- Both people in the household can generate the list, with the same permissions.
- Equal ingredients from different recipes are added up in one line when the unit is the same; different units stay as separate lines, nothing is converted. An ingredient without quantity ("sal al gusto") appears once, without a number. The list covers every recipe of the whole planned week.
- Success is: the two people no longer work out by hand what to buy.
- The list covers every recipe of the whole planned week. Adding items by hand, marking as bought and clearing the list belong to the sibling story #40.
- The shopping list is single and shared by the whole household: either person can generate it and both see the same list. If the menu changes after it is generated, the person regenerates it when they request it; products already marked as bought are kept. Adding products by hand, marking them as bought and clearing the list belong to the sibling story #40.
- If the menu is empty, the person sees a message saying there is nothing to generate.
