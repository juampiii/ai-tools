# Mark a recipe as favourite

**Work item:** #101 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of the household, I want to mark a recipe as favourite and filter the recipe list to show only favourites, so that we find the recipes we cook most without scrolling the whole book.

## Context and problem

- From the work item #101: only the title "Mark a recipe as favourite"; no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".
- Problem: in a long recipe book, the recipes the household cooks most are hard to find. Success is finding them without scrolling the whole book.

## Business rules

- A favourite is shared by the household: if one person marks a recipe, both see it as favourite.
- Either person can mark a recipe as favourite and can remove the mark later, from any recipe they can see in the recipe book.
- The recipe list can be filtered to show only favourites.
- Favourites do not change the weekly menu or the shopping list.
- There is no limit on the number of favourites.
- If a recipe is deleted, it disappears from the favourites too.

## Acceptance criteria

### Happy path

- Given a recipe that is not a favourite, when a member of the household marks it as favourite, then it is shown as favourite to both people.
- Given a favourite recipe, when either person removes the mark, then it is no longer shown as favourite to either person.
- Given a recipe book with favourite and non-favourite recipes, when a person filters the list to show only favourites, then only the favourite recipes are listed.
- Given the favourites filter is on, when the person turns it off, then the whole recipe list is shown again.

### Edge cases

- Given a favourite recipe, when it is deleted, then it no longer appears in the recipe list or in the favourites filter.
- Given a household with many favourites, when the person marks another one, then it is accepted (no limit).
- Given favourite recipes, when the weekly menu is planned or the shopping list is obtained, then the result is the same as if no recipe were a favourite.

## Out of scope

- Using favourites in the weekly menu or the shopping list.
- A specific message or behaviour for the favourites filter when there are no favourites.
- Ranking or rating recipes, categories or tags, and automatic suggestions of favourites.

## Confirmed decisions

- Favourites are shared by the household, not personal.
- Either person can mark and remove the mark, on any recipe they can see.
- The benefit is finding the most-cooked recipes without scrolling the whole book, using a favourites filter on the recipe list.
- Favourites do not change the weekly menu or the shopping list.
- No limit on favourites; a deleted recipe disappears from the favourites.
- The empty-filter message and the exclusions (ranking, rating, categories, tags, suggestions) are out of scope for now.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- "Shared recipe book": favourites apply to recipes in the shared recipe book, so recipes must exist there.
