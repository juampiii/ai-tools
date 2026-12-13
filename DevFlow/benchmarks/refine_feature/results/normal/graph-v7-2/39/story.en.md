# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Needs refinement

## User story
As a member of the household (the owner or their partner), I want to generate a shopping list with all the ingredients of the recipes in the weekly menu, so that I don't have to review the recipes one by one before going shopping.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it, which they use on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number). Today the two people have to work out by hand what to buy. This story covers only generating the list from the menu. Later management of the list belongs to story #40.

## Business rules
- Both people in the household can generate the shopping list.
- The list covers every recipe of the whole planned week.
- The same ingredient appearing in different recipes is added up into one line when the unit is the same.
- When the same ingredient appears with different units, each unit stays as a separate line. No unit conversion is done.
- An ingredient with no quantity and no unit appears only once, with just its name and no quantity, even if it is in several recipes.
- If the menu changes after the list was generated, the list is regenerated only when the user requests it.
- When the list is regenerated, items already marked as bought are kept and stay bought.

## Acceptance criteria
### Happy path
- Given a weekly menu with recipes, when either person in the household generates the shopping list, then they get a list with all the ingredients of every recipe of the whole planned week.
- Given the same ingredient appears in several recipes with the same unit, when the list is generated, then it appears in one line with the quantities added up.
- Given an ingredient without quantity or unit (for example "sal al gusto") appears in one or more recipes, when the list is generated, then it appears once, with only its name and no quantity.
- Given the menu has changed since the list was generated, when the user requests regeneration, then the list is regenerated from the menu and the items already marked as bought are kept.

### Errors
- Given the menu is empty, when the user tries to generate the list, then they see a message saying there is nothing to generate.

### Edge cases
- Given the same ingredient appears in different recipes with different units (for example grams and tablespoons), when the list is generated, then each unit appears as a separate line and no quantities are converted.
- Given an item already marked as bought comes up again from the recipes of the menu, when the list is regenerated, then the item stays marked as bought.

## Out of scope
- Choosing a week other than the current one (for example, the next week).
- Treating an ingredient as the same when its name varies in capitalization or plural (for example "tomate" and "Tomates").
- What the user sees when the menu has recipes but none of them has ingredients.
- The message shown when generation fails for any other reason.
- Whether the ingredients of a recipe that appears several times in the weekly menu (for example, at lunch and at dinner) are counted each time, duplicating quantities, or only once.
- Whether, when regenerating after a recipe has been edited or removed from the menu, the not-yet-bought items that came from that recipe are removed from the list.

## Confirmed decisions
- Both people in the household can generate the shopping list.
- The list covers every recipe of the whole planned week.
- The person gets a list with all the ingredients of the menu recipes, so they don't have to review them one by one before going shopping.
- Success is that the two people no longer work out by hand what to buy, and the list covers every recipe of the whole planned week.
- This story covers only generating the list from the menu. Later management of the list belongs to story #40.
- Equal ingredients from different recipes are added up in one line when the unit is the same. Different units stay as separate lines, and nothing is converted.
- An ingredient without quantity or unit, such as "sal al gusto", appears once, only with its name and no quantity, even if it is in several recipes.
- If the menu is empty, the user sees a message saying there is nothing to generate.
- If the menu changes after the list was generated, the user regenerates it on request. The list is regenerated only on the user's request, when the menu has changed since it was generated.
- When the list is regenerated, items already marked as bought are kept, so they stay bought even if they come up again from the menu recipes.
- Adding items by hand, marking items as bought and clearing the list belong to the sibling story #40.

## Open questions
- When the list is regenerated, what happens to the products not yet marked as bought and to those added by hand: are they kept as they are, replaced by those from the menu, or combined with them? And if an already bought product is still needed according to the menu, is it added again as pending or considered covered?
