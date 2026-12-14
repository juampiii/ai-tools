# Generate a shopping list from the weekly menu

**Work item:** #39 (no link available; no tracker access in this run). Parent epic: #33 "Shared household meal planning and shopping".
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to generate a shopping list from the weekly menu, so that I know what to buy for the week's recipes without going through each recipe by hand.

## Context and problem

- Source, epic #33: two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket.
- Source, epic #33: recipe ingredients have a name, an optional quantity and an optional unit. A line such as "sal al gusto" has no number.
- Source, work item #39: the description holds only the title.
- Sibling items (titles only): #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book". Adding items by hand, marking items as bought and clearing the list belong to #40 (confirmed).

## Business rules

- Either household member can generate the list, and both see the same household list.
- The list is generated from the planned week and covers every recipe of that whole week. The user does not choose another week.
- The same ingredient coming from different recipes is added up into one line when the unit is the same.
- The same ingredient with different units stays as separate lines; nothing is converted.
- An ingredient without quantity (for example "sal al gusto") appears once, without a number.
- Ingredients are treated as the same only when their names are identical as written. Treating names that differ only in upper/lower case or accents as the same is out of scope for now.
- If the menu changes after the list was generated, the list is regenerated only when the user asks for it.
- When the list is regenerated, items already marked as bought are kept.
- If the menu is empty, no list is generated and the user sees a message saying there is nothing to generate.

## Acceptance criteria

### Happy path

- Given a planned week with several recipes, when a household member generates the list, then the list contains the ingredients of every recipe of that week.
- Given two recipes that both use 200 g of rice, when the list is generated, then it shows one line of rice with 400 g.
- Given two recipes that use the same ingredient in different units, when the list is generated, then each unit appears as its own line and nothing is converted.
- Given the partner of the person who generated the list, when they open the household list, then they see the same list.
- Given a list already generated and a menu that has since changed, when the user asks to regenerate it, then the list reflects the new menu and the items already marked as bought are kept.

### Errors

- Given a menu with no recipes, when the user tries to generate the list, then no list is generated and a message says there is nothing to generate.

### Edge cases

- Given an ingredient without quantity used by several recipes, when the list is generated, then it appears once, without a number.
- Given the menu changes after generation, when the user does nothing, then the existing list is not changed.
- Given two ingredients whose names differ only in upper/lower case or accents, when the list is generated, then they are not combined.

## Out of scope

- Adding items by hand, marking items as bought and clearing the list (belong to #40).
- Subtracting what the household already has at home.
- Adjusting quantities by number of servings, grouping by supermarket aisle, prices, and sending the list outside the application ("for now").
- Treating names that differ only in upper/lower case or accents as the same ingredient ("for now").
- Any special rule for a recipe that appears several times in the week ("for now"). The story does not define it.
- Choosing a week other than the planned one.
- On regeneration, any special handling of an already-bought item that is now needed in a larger quantity ("for now"). The story does not define it.
- On regeneration, any rule about items added by hand ("for now"). The story does not define it; it is left to #40.

## Confirmed decisions

- Language of the conversation: Spanish. Language of the story: English.
- The household shares one list and either member can generate it.
- The list covers every recipe of the whole planned week.
- Ingredient combination rule (same unit added up, different units separate, no quantity shown once).
- Regeneration only on request, keeping items already marked as bought. This replaces the earlier proposal of warning before replacing the list.
- Split with #40: manual items, marking as bought and clearing belong to #40.
- An empty menu produces a message and no list.
- What the household already has at home is not subtracted.
- Servings scaling, aisle grouping, prices and sending the list are out of scope for now.
- Name matching beyond identical names, and special handling of repeated recipes, are out of scope for now (the user answered "out of scope for now" three times; read as exclusions).
- A larger quantity of an already-bought item and items added by hand on regeneration are out of scope for now.

## Pending proposals

None.

## Open questions

None. The behaviours the user left out of scope for now (repeated recipes, larger quantity of an already-bought item, items added by hand on regeneration) are listed under "Out of scope". Technical planning must not invent a rule for them; it should ask if they turn out to matter.

## Dependencies

- "Plan the weekly menu": provides the menu this story reads.
- "Shared recipe book": provides the recipes and their ingredients.
- #40 "Manage the household shopping list": handles the list after it is generated (manual items, marking as bought, clearing).
