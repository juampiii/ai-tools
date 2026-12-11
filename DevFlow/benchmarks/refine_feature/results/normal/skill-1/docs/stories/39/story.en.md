# Generate a shopping list from the weekly menu

**Work item:** #39 (no link available; tracker not accessible in this run)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to generate a shopping list from all the recipes of the planned week, so that I know what to buy at the supermarket without going through each recipe by hand.

## Context and problem

- Work item #39 has only a title; no description or acceptance criteria. (From the tracker extract.)
- Parent epic #33, "Shared household meal planning and shopping" (from the tracker extract): two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket.
- Recipe ingredients have a name, an optional quantity and an optional unit. A line like "sal al gusto" has no number. (From the epic.)
- Sibling items, by title only: #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book". This story covers generating (and regenerating) the list from the menu; working with the list afterwards belongs to #40.

## Business rules

1. The shopping list is shared by the whole household: either member can generate it, and both see the same one.
2. The list covers every recipe of the whole planned week. The user does not choose a subset.
3. Equal ingredients from different recipes are added up into one line when they have the same unit.
4. The same ingredient with different units stays as separate lines. Nothing is converted.
5. An ingredient without quantity (for example "sal al gusto") appears once, without a number.
6. If the menu changes after the list was generated, the list is updated only when the user asks to regenerate it. Items already marked as bought are kept.
7. The household's stock at home is not subtracted from the list.

## Acceptance criteria

### Happy path

- Given a planned week with several recipes, when a member of the household generates the list, then the list contains the ingredients of every recipe of that week.
- Given two recipes that both use the same ingredient in the same unit, when the list is generated, then that ingredient appears in one line with the sum of the quantities.
- Given two recipes that use the same ingredient in different units, when the list is generated, then that ingredient appears in separate lines, one per unit, with no conversion.
- Given recipes that use an ingredient without quantity (for example "sal al gusto"), when the list is generated, then that ingredient appears once, without a number, however many recipes use it.
- Given a list already generated, when the menu changes and the user asks to regenerate it, then the list reflects the new menu and the items already marked as bought are kept.
- Given the owner generated the list, when their partner opens it, then they see the same list.

### Errors

- Given the menu has no recipes, when the user tries to generate the list, then they see a message saying there is nothing to generate.

### Edge cases

- Given the menu changes after the list was generated, when the user does not ask to regenerate, then the existing list stays unchanged.

## Out of scope

- Scaling quantities by number of servings or people (for now).
- Showing which recipes each item comes from (for now).
- Subtracting what the household already has at home.
- Adding items by hand, marking items as bought and clearing the list (these belong to #40).
- Sorting the list by supermarket aisle, and sharing or syncing beyond the household's own two members.
- Changing the needed quantity of an item already marked as bought when the menu changes (for now; the bought item is simply kept).

## Confirmed decisions

- Either member of the household can generate the list and both see the same result.
- The list covers every recipe of the whole planned week.
- Same ingredient with same unit is added up; different units stay as separate lines with no conversion; an ingredient without quantity appears once, without a number.
- Scaling by servings is out of scope for now.
- Subtracting stock at home is out of scope; adding by hand, marking as bought and clearing belong to #40.
- Regeneration happens only on request, and items already marked as bought are kept.
- An empty menu shows a message saying there is nothing to generate.
- Showing the source recipes of each item is out of scope for now.
- Sorting by supermarket aisle, and sharing or syncing beyond the two household members, are out of scope for now.
- How regeneration treats an item already marked as bought whose needed quantity changed after a menu change (for example 500 g bought, 700 g now needed) is out of scope for now. This story only guarantees that bought items are kept.

## Pending proposals

Round 2 (all **pending confirmation**; the former proposal 3 was confirmed and moved to decisions):

1. **Blocking. Mixed quantities.** If an ingredient has a quantity in one recipe and none in another (for example "2 tomatoes" and "tomato to taste"), it appears in one line with the quantity that exists (2 tomatoes); the line without quantity does not add a second line.
2. **Blocking. Regeneration, items not bought.** When the list is regenerated, items that are not marked as bought are recalculated from the current menu. An item that no longer comes from any recipe disappears unless it was marked as bought.

## Open questions

1. Non-blocking: how long is the planned week (the menu has one planned week at a time)? Assumed from "the whole planned week"; it belongs to "Plan the weekly menu".

## Dependencies

- Depends on "Plan the weekly menu" and "Shared recipe book" (the menu and its recipes must exist). Their exact scope has not been checked, since only titles are known.
- Depends on #40 for the "marked as bought" state that regeneration must keep; this story only needs to preserve it.
