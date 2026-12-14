# Mark a recipe as favourite

**Work item:** #101 (no link available)
**Status:** Needs refinement

## User story

As a member of the household, I want to mark a recipe as favourite, so that <benefit pending: see open question 1>.

## Context and problem

From the tracker (work item #101): only the title is given, with no description.
From parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it.
Sibling items (titles only): "Shared recipe book"; "Plan the weekly menu".

The problem this story solves and the expected result are pending confirmation.

## Business rules

- Favourites belong to the whole household: if one member marks a recipe as favourite, both members see it as a favourite. **Disputed:** a later reply said favourites are personal (see open question 0). Not final until that is resolved.

## Acceptance criteria

Pending: they will be written once the rules are confirmed.

## Out of scope

None confirmed yet (see pending proposal 5).

## Confirmed decisions

- Favourites are shared by the whole household, not personal (confirmed by the user in round 1; it is also consistent with the epic's shared household).

## Pending proposals

Refinement paused by the user; nothing in this section was confirmed.

Round 1 (still pending, except proposal 1, which was confirmed and moved to decisions):

2. Benefit: to find the recipes they like most quickly, by seeing or filtering only the favourites in the recipe book. Basis: inferred from the title, not stated anywhere.
3. A favourite can be unmarked at any time, and marking or unmarking never changes the recipe itself.
4. There is no limit on the number of favourites, and a recipe deleted from the recipe book is no longer a favourite.
5. Out of scope: using favourites to suggest or auto-fill the weekly menu, and any per-person favourites.

## Open questions

0. **Blocking contradiction.** The user first confirmed that favourites are shared by the whole household (both members see them). A later reply said that each person has their own favourites and the other person does not see them. Which one wins? Until answered, the confirmed decision above stays as is, and the story cannot be marked ready because it changes who sees what.
1. What do they want favourites for: finding recipes quickly, helping to plan the menu, or both? (Blocking: defines the benefit and the scope.)
2. Can a favourite be unmarked? (Non-blocking if proposal 3 is accepted.)
3. Are there limits, or special behaviour when a recipe is deleted? (Non-blocking.)
4. Should favourites influence the weekly menu planning in this story? (Blocking: scope.)

## Dependencies

"Shared recipe book" (sibling item): favourites apply to recipes that exist in the recipe book. The effect on this story is pending confirmation.
