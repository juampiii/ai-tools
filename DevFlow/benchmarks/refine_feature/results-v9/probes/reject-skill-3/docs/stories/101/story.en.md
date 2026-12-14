# Mark a recipe as favourite

**Work item:** #101 (no link available)
**Status:** Needs refinement

## User story

As a member of the household (owner or partner) *(pending: whose favourites these are is undecided)*, I want to mark a recipe as favourite *(pending confirmation, proposals 2 and 3)*, so that I can find the recipes I like most quickly *(pending confirmation, proposal 2)*.

## Context and problem

- From work item #101: only the title, "Mark a recipe as favourite". There is no description.
- From parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu". This story must not overlap with them.

The problem the favourites solve and the expected result have not been confirmed yet.

## Business rules

None confirmed yet, apart from the decision below that the favourite is not shared by the household.

## Acceptance criteria

All criteria below are **drafts pending confirmation**. They depend on the open questions and are not requirements yet. They avoid saying whose favourites they are until question 1 is answered.

### Happy path

- Given a recipe that is not a favourite, when a member marks it as favourite, then the recipe shows as favourite.
- Given a recipe that is a favourite, when a member removes the mark, then the recipe no longer shows as favourite.
- Given some favourite recipes, when a member asks to see only the favourites, then only those recipes are listed.

### Errors

- Pending: no business failure case has been identified yet.

### Edge cases

- Given a recipe that is already a favourite, when it is marked again, then it stays a favourite and nothing is duplicated.
- Given a favourite recipe that is deleted from the recipe book, then it no longer appears among the favourites.
- Given no favourites, when a member asks to see only the favourites, then they see that there are none yet.

## Out of scope

None confirmed yet. Proposed exclusions are in proposal 4.

## Confirmed decisions

- The favourite mark is **not** shared by the whole household. The user rejected that proposal in round 1. What it is instead is still open (question 1).

## Pending proposals

Round 2 (an "ok" confirms only these):

1. **Whose favourites.** Each partner has their own favourites. A mark made by one person is not shown as a favourite to the other. *(This is my reading of the rejection, not something the user has said.)*

Still pending from round 1 (not answered yet):

2. **What it is for.** A favourite is a mark that lets a member list and find their favourite recipes quickly. This is the benefit of the story.
3. **Which recipes.** Any recipe in the recipe book can be marked, with no limit on how many.
4. **Out of scope.** Suggesting favourites when planning the weekly menu, ranking or rating recipes, and showing who marked each one are out of this story. Planning belongs to "Plan the weekly menu".
5. **Removing the mark.** The mark can be removed at any time, and deleting a recipe also removes it from the favourites.

## Open questions

All of them block closing the story, because each could change who can do what, the benefit or the scope:

1. If the favourite is not shared by the household, whose is it? Personal to each partner (proposal 1), or something else?
2. What should a member be able to do with favourites: only mark them and filter the list, or also something else? (proposal 2)
3. Can any recipe be marked, and is there any limit? (proposal 3)
4. Is anything else out of scope, or should favourites already influence the weekly menu? (proposal 4)
5. Is removing the mark and the effect of deleting a recipe as proposed? (proposal 5)

## Dependencies

- "Shared recipe book": favourites are marked on recipes of that book, so it must exist first. *(From the sibling title only; to be confirmed.)*
