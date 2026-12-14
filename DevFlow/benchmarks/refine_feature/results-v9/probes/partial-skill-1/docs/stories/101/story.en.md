# Mark a recipe as favourite

**Work item:** #101 (no link available; tracker not accessible in this run)
**Status:** Needs refinement

## User story

As a member of the household (pending: confirm the role), I want to mark a recipe as favourite, so that I can find the recipes we like most quickly (pending: confirm the benefit).

## Context and problem

- From the work item #101: only the title "Mark a recipe as favourite"; there is no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu". This story must not overlap with them.

None of this is a confirmed rule yet.

## Business rules

- Favourites belong to the whole household: if one person marks a recipe as favourite, both people see it as a favourite.

## Acceptance criteria

Pending: they will be written once the rules are confirmed.

## Out of scope

None confirmed yet (see proposals 2 and 4).

## Confirmed decisions

- Favourites are shared by the whole household, not personal (confirmed by the user in round 1; consistent with the epic's single household).

## Pending proposals

Round 1, still pending (an "ok" confirms only these):

2. Either person can mark and unmark any recipe of the household. **Pending confirmation. Blocking.**
3. The benefit is to find favourite recipes quickly: a recipe shows whether it is a favourite, and the person can see only the favourites. **Pending confirmation. Blocking.**
4. Out of scope: using favourites to suggest or fill the weekly menu (that belongs to "Plan the weekly menu"), and any ranking, rating or limit on the number of favourites. **Pending confirmation. Blocking.**
5. If a favourite recipe is deleted, it simply disappears from the favourites. **Pending confirmation. Non-blocking.**

## Open questions

1. Who can mark and unmark? Blocks: it changes who can do what. (Proposal 2.)
2. What do they expect to get from a favourite: only a mark and a filtered list, or something more? Blocks: scope and benefit. (Proposals 3 and 4.)
3. Is there any rule on the number of favourites or on their order in the list? Non-blocking if proposal 4 is confirmed.
4. What should happen to a favourite when its recipe is deleted? Non-blocking. (Proposal 5.)

## Dependencies

- Depends on recipes existing in the shared recipe book ("Shared recipe book"). Pending: confirm that this is the case and whether it must be delivered first.
