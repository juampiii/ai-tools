# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57 (no link available; tracker not accessed, information supplied by the user)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to record my own dietary restrictions and be warned when a recipe I add to the weekly menu conflicts with the profile of either of us, so that we eat safely and do not plan recipes that are not suitable for one of us.

## Context and problem

- From the work item #57: only the title. There is no description.
- From the parent epic #44, "Eating safely and well":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes in a shared recipe book and plan the week's menu from it.
  - Some recipes are not suitable for one of them (an allergy, a diet).
- Sibling items (titles only): "Plan the weekly menu", "Shared recipe book", #39 "Generate a shopping list from the weekly menu".
- Expected result: each person has their own dietary profile, recipes carry tags for the restrictions they respect, and the household is warned about conflicts when a recipe is added to the weekly menu.

## Business rules

1. Each person of the household has their own dietary profile. Each person edits only their own profile.
2. A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is not allowed.
3. Allergies (nut allergy, shellfish allergy) are "strict": their warning is shown in red. Diets (vegetarian, vegan, gluten-free, lactose-free) are "preference": their warning is shown in yellow.
4. A new profile is empty and produces no warnings.
5. A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
6. A recipe without tags counts as "not checked" and shows a neutral warning saying that it was not checked.
7. Only the tags count. Detecting restrictions from the ingredients of a recipe is not done.
8. When a recipe is added to the weekly menu and it conflicts with the profile of either person, a warning names the person and the restriction. The warning never blocks: the recipe can still be added.
9. When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed (only their warnings are recalculated).
10. If neither profile has restrictions, adding an untagged recipe shows no "not checked" warning, because there is nothing to check against.
11. The tags a recipe can carry are the same fixed list of six restrictions, and no others.

## Acceptance criteria

### Happy path

- Given a person with an empty profile, when they add any recipe to the weekly menu, then no warning is shown for them.
- Given a person whose profile has "nut allergy" and a tagged recipe that does not carry the nut-allergy tag, when either person adds it to the weekly menu, then a red warning names that person and "nut allergy", and the recipe is added anyway.
- Given a person whose profile has "vegetarian" and a tagged recipe that does not carry the vegetarian tag, when it is added to the weekly menu, then a yellow warning names that person and "vegetarian", and the recipe is added anyway.
- Given a recipe that conflicts with the profiles of both people, when it is added to the menu, then a warning for each person and each conflicting restriction is shown.
- Given a person who changes their profile, when the weekly menu is opened next, then its warnings reflect the new profile and the planned recipes are unchanged.
- Given a person, when they edit a profile, then they can edit only their own and not their partner's.

### Errors

- No business failure identified yet; see Open questions.

### Edge cases

- Given a recipe without any tags and at least one profile with restrictions, when it is added to the weekly menu, then a neutral warning says it was not checked, and the recipe is added anyway.
- Given a recipe without any tags and both profiles empty, when it is added to the weekly menu, then no warning is shown.
- Given a restriction not in the fixed list, when a person tries to record it, then it cannot be recorded (free text is not allowed).

## Out of scope

- Free-text restrictions.
- Detecting restrictions from a recipe's ingredients.
- Inferring one restriction from another (for example vegan implies vegetarian).
- Changing the tags of a recipe after it was created (confirmed "out of scope for now" in round 3).
- Planning the weekly menu itself, managing the recipe book and the shopping list (#39); the sibling items cover them. Confirmed "out of scope for now".

## Confirmed decisions

- Per-person profile, edited only by its owner.
- Fixed list of six restrictions; allergies are strict (red), diets are preference (yellow).
- Conflict detection relies only on recipe tags set by the recipe's creator; untagged recipes show a neutral "not checked" warning.
- Warnings appear when adding a recipe to the weekly menu, never block, and are recalculated on opening the menu after a profile change; planned menus are not changed.
- A new profile is empty and produces no warnings.
- With both profiles empty, an untagged recipe shows no "not checked" warning (confirmed "ok" in round 2).
- Recipe tags are the same six restrictions as the profile list (confirmed "ok" in round 3).
- Changing a recipe's tags after creation is out of scope for now.
- Each tag is treated separately: a vegan tag does not count as vegetarian (answered "out of scope for now" to question 3 in round 5; the story does not infer one restriction from another).

## Pending proposals

Round 4. Your round-3 replies 1 and 3 repeated rules that were already confirmed and did not answer these, and there was no proposal 5, so they stay pending. Reply "ok" or answer each one.

1. **Conflict rule.** A person is in conflict with a recipe when the recipe has at least one tag and lacks the tag of one of that person's restrictions. A "not checked" recipe gives only the neutral warning, not a conflict. *(Blocking: it defines the acceptable result.)*
2. **Where warnings appear.** Only when adding to the weekly menu and when opening the menu. Showing them when viewing a recipe in the recipe book is out of scope. *(Non-blocking.)*

## Open questions

None besides the pending proposals above, which are the blockers.

## Dependencies

- "Shared recipe book": recipes and their tags are created there; the tag setting is assumed to be part of this story, to be confirmed with that item.
- "Plan the weekly menu": the warnings are shown where recipes are added to the menu and when the menu is opened.
