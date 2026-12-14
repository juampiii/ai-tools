# Generate a shopping list from the weekly menu

**Work item:** #39 (no link available; tracker not accessible in this run)
**Status:** Ready for technical planning

## User story

As a member of the household, I want to generate a shopping list from the recipes in the weekly menu, so that I know what to buy at the supermarket without going through each recipe by hand.

## Context and problem

- From the epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket.
- From the epic: recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- From the tracker: work item #39 has only a title. Sibling items (titles only): #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book".

## Business rules

- Either of the two household members can generate the list, and both see the same one.
- The list covers every recipe of the whole planned week.
- The same ingredient coming from different recipes is added up in one line when the unit is the same. Different units stay as separate lines; nothing is converted.
- An ingredient with no quantity (for example "sal al gusto") appears once, without a number, and is not added up.
- What the household already has at home is not subtracted.
- If the menu changes after the list was generated, the user regenerates the list on request. On regeneration, the items not yet bought are replaced by those of the current menu, and the items already marked as bought are kept as they are and not duplicated. If more quantity is needed than was bought, the list shows only the quantity still needed.
- Adding items by hand, marking items as bought and clearing the list belong to #40.

## Acceptance criteria

### Happy path

- Given a planned week with several recipes, when a household member generates the list, then the list contains the ingredients of every recipe of the week.
- Given two recipes that use the same ingredient with the same unit, when the list is generated, then that ingredient appears in one line with the quantities added up.
- Given two recipes that use the same ingredient with different units, when the list is generated, then it appears in separate lines, one per unit, with no conversion.
- Given a recipe line without quantity (such as "sal al gusto"), when the list is generated, then it appears once, without a number.
- Given the other household member, when they open the list, then they see the same list.
- Given a generated list and a menu that was changed afterwards, when the user asks to regenerate it, then the items not yet bought reflect the new menu and the items already marked as bought are kept without being duplicated.

### Errors

- Given a menu with no recipes, when the user tries to generate the list, then they see a message saying there is nothing to generate.

### Edge cases

- Given an item already marked as bought whose ingredient is still in the menu but now needs a larger quantity, when the user regenerates the list, then the bought item is kept and the list shows only the quantity still needed.

## Out of scope

- Subtracting what the household already has at home.
- Converting between units.
- Adding items by hand, marking items as bought and clearing the list (#40).
- Prices and supermarket sections or ordering.
- Special handling of a recipe planned on several days, and adjusting quantities by number of people ("out of scope for now"). This story does not define them.

## Confirmed decisions

- Role and sharing; merging of ingredients and lines without quantity (round 1).
- Regeneration is on request and keeps items already bought; manual edits belong to #40 (round 1).
- The list covers the whole planned week (round 1).
- Empty menu shows a message; stock at home is not subtracted; no unit conversion (round 1).
- Prices and supermarket sections or ordering are out of scope (round 2).
- Regeneration details as written in the business rules (round 3, proposal 1, confirmed with "ok").
- Repeated recipes and adjustment by number of people are out of scope for now (rounds 2 to 4).

## Pending proposals

None.

## Open questions

None blocking. For technical planning (non-blocking): the story does not define what the list shows when the same recipe is planned on several days; the team decides it when that is brought into scope.

## Dependencies

- "Plan the weekly menu": provides the menu the list is generated from.
- "Shared recipe book": provides the recipes and their ingredients.
- #40 "Manage the household shopping list": where the list is edited and items are marked as bought; regeneration here has to respect the bought marks that #40 provides.
