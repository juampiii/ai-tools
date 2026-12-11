# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker not accessible in this run)
**Status:** Ready for technical planning

## User story

As a member of the household (the owner or their partner), I want to mark a recipe as favourite and filter the recipe list to see only the favourites, so that I can quickly find the recipes we cook most without going through the whole recipe book.

## Context and problem

- From the work item #101: only the title "Mark a recipe as favourite"; there is no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".
- Problem (confirmed by the user): finding the recipes they cook most means going through the whole recipe book. Expected result: they can mark those recipes as favourites and show only those.

## Business rules

- The favourites belong to the household: there is one shared list. Either person can mark or unmark any recipe, and both see the same marks.
- A recipe is either a favourite or not. Levels or categories of favourites do not exist.
- A person marks a recipe as favourite, and can unmark it later, with one tap from the recipe's page.
- The recipe list can be filtered to show only the favourite recipes.
- There is no limit to the number of favourites.
- When a recipe is deleted, it stops being among the favourites.

## Acceptance criteria

### Happy path

- Given a recipe that is not a favourite, when either person marks it as favourite from the recipe's page, then the recipe is a favourite and both people see it as a favourite.
- Given a favourite recipe, when either person unmarks it from the recipe's page, then it is no longer a favourite for either person.
- Given a recipe list with favourite and non-favourite recipes, when a person filters by favourites, then only the favourite recipes are shown.
- Given the filter by favourites is active, when the person removes the filter, then all the recipes are shown again.

### Edge cases

- Given a household with many favourites, when another recipe is marked, then it is marked without any limit.
- Given a favourite recipe, when it is deleted, then it no longer appears among the favourites.
- Given no recipe is a favourite, when a person filters by favourites, then no recipes are shown.

## Out of scope

- Any effect of the favourites on the weekly menu or the shopping list (belongs to "Plan the weekly menu").
- Creating or sharing recipes (belongs to "Shared recipe book").
- Levels or categories of favourites.
- The behaviour of marking a recipe that is already a favourite, or unmarking one that is not (set aside by the user for now).

## Confirmed decisions

- One shared household list of favourites; either person can mark or unmark, and both see the same marks.
- Mark and unmark with one tap from the recipe's page. No levels or categories, for now.
- The benefit is finding quickly the recipes they cook most, by filtering the list to show only the favourites.
- No effect on the weekly menu or the shopping list; creating or sharing recipes is out of scope, for now.
- No limit on favourites; a deleted recipe stops being a favourite.
- The criterion "no recipes shown when there are no favourites" follows from the filter rule; it adds no new decision.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- The story needs recipes and a recipe list to exist, which "Shared recipe book" covers (from the epic's sibling titles). The order of delivery is decided during planning and does not block this story.
