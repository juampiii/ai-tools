# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57 (no link available; tracker not accessed)
**Status:** Needs refinement

## User story

As a member of the household, I want to record my own dietary restrictions and be warned when a recipe I add to the weekly menu conflicts with the restrictions of either of us, so that we do not choose a recipe that is unsuitable for one of us.

## Context and problem

- Source: work item #57. The description contains only the title.
- Source: parent epic #44, "Eating safely and well".
  - Two people (the owner and their partner) share one household.
  - They keep recipes in a shared recipe book and plan the week's menu from it.
  - Some recipes are not suitable for one of them (an allergy, a diet).
- Related items (titles only): "Plan the weekly menu", "Shared recipe book", #39 "Generate a shopping list from the weekly menu". This story must not duplicate them.

## Business rules

Confirmed in round 1:

1. Each person of the household has their own dietary profile, and each person edits only their own.
2. A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is not allowed.
3. Allergies (nut allergy, shellfish allergy) are "strict": their warning is shown in red. Diets (vegetarian, vegan, gluten-free, lactose-free) are "preference": their warning is shown in yellow.
4. A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
5. A recipe without tags counts as "not checked" and shows a neutral warning saying that it was not checked.
6. Only the tags count. Detecting restrictions from the ingredients of a recipe is not part of this story.
7. When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The warning never blocks: the recipe can still be added.
8. The recipe list can be filtered by "suitable for everyone in the household".
9. A new profile is empty, so it produces no warnings.
10. When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed (the recipes in them stay).
11. A recipe conflicts with a person when it has at least one tag but lacks the tag for one of that person's restrictions (round 3).

## Acceptance criteria

Provisional: they only use confirmed rules and will be completed when the open questions are answered.

### Happy path

- Given a person with the "nut allergy" restriction, when someone adds to the weekly menu a recipe that does not carry the "nut allergy" tag, then a red warning names that person and "nut allergy", and the recipe is added anyway.
- Given a person with the "vegetarian" restriction, when someone adds a recipe that does not carry the "vegetarian" tag, then a yellow warning names that person and "vegetarian", and the recipe is added anyway.
- Given a recipe that carries the tags for all restrictions of both people, when it is added to the weekly menu, then no warning is shown.
- Given a person edits their profile, when they save, then only their own restrictions change and the other person's profile is untouched.

### Errors

- None identified yet.

### Edge cases

- Given a recipe without tags, when it is added to the weekly menu, then a neutral "not checked" warning is shown and the recipe is added.
- Given a recipe that conflicts with both people, when it is added to the weekly menu, then a warning is shown for each person and restriction involved.

## Out of scope

- Free-text restrictions.
- Detecting restrictions from the ingredients of a recipe.
- Language of the restriction names and warnings (decided out of scope for now).
- One restriction implying another (for example, "vegan" counting as "vegetarian"): out of scope for now. Each tag is independent, so a recipe suits a vegetarian only if it carries the "vegetarian" tag.
- Changing the tags of a recipe after it is created, and who may do it (out of scope for now). Tags are set when the recipe is created.
- Recalculating menu warnings when a recipe's tags change (out of scope for now).

## Confirmed decisions

- Each person edits only their own profile (round 1).
- Fixed list of six restrictions; allergies are strict (red), diets are preference (yellow) (round 1).
- Recipe tags set by the creator decide conflicts; untagged recipes are "not checked" with a neutral warning (round 1).
- The warning never blocks adding a recipe (round 1).
- The recipe list can be filtered by "suitable for everyone in the household". This replaces my earlier proposal to leave filtering out of scope (round 1).
- A new profile is empty and produces no warnings (round 2).
- No restriction implies another; "vegan" does not count as "vegetarian" (round 2, out of scope for now).
- On a profile change, the warnings of the current menu are recalculated when the menu is next opened; planned menus are not changed (round 2).

## Pending proposals

Round 5:

1. **Filter (blocking).** "Suitable for everyone in the household" shows only recipes that carry the tags for all restrictions of both people. "Not checked" recipes are not shown by it. Rule 8 stays as it is. *Pending confirmation.*

## Open questions

1. **Blocking.** The filter stays in this story (rule 8, reconfirmed in round 5). Still unanswered: should "not checked" (untagged) recipes appear in "suitable for everyone in the household"? Yes or no. Proposal 1 says no.

## Dependencies

- "Shared recipe book": recipes must be able to carry tags and be listed and filtered.
- "Plan the weekly menu": the warning is shown when adding a recipe to the menu.
