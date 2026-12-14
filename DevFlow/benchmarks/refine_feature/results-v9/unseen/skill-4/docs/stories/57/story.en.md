# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of a two-person household, I want to record my own dietary restrictions, be warned when a recipe I add to the weekly menu conflicts with the profile of either of us, and filter the recipe list by what suits everyone, so that we do not plan meals that one of us cannot or prefers not to eat.

## Context and problem

- From the epic #44, "Eating safely and well": two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them (an allergy, a diet).
- Work item #57 has only a title; there is no description or acceptance criteria. The rules below were defined with the user during refinement.
- Sibling items (titles only): "Plan the weekly menu"; "Shared recipe book"; #39 "Generate a shopping list from the weekly menu".

## Business rules

1. Each person of the household has their own dietary profile, and each person edits only their own. Both profiles are taken into account when checking a recipe.
2. A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is not allowed.
3. Allergies (nut allergy, shellfish allergy) are "strict": their warning is shown in red. Diets (vegetarian, vegan, gluten-free, lactose-free) are "preference": their warning is shown in yellow.
4. A new profile is empty, and an empty profile produces no warnings.
5. A recipe carries tags for the restrictions it respects, taken from the same fixed list. The person who creates the recipe sets them. Only the tags count; restrictions are never detected from the ingredients. A tag does not imply others: for example, a "vegan" recipe is not automatically vegetarian or lactose-free, and each tag is set explicitly.
6. A recipe without tags counts as "not checked" and shows a neutral warning saying that it was not checked. This warning appears only if at least one of the two profiles has a restriction.
7. When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The warning never blocks: the recipe can still be added.
8. When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
9. The recipe list can be filtered by "suitable for everyone in the household". The filter shows only the recipes tagged with every restriction in both profiles. Untagged recipes (not checked) are not shown. If both profiles are empty, all recipes are shown.
10. The recipe book shows no dietary warning on each recipe; the only dietary feature there is the filter. Warnings appear in the weekly menu.

## Acceptance criteria

### Happy path

- Given a person who has "nut allergy" in their profile and a recipe without the "nut allergy" tag but with other tags, when either person adds the recipe to the weekly menu, then a red warning names that person and "nut allergy", and the recipe is added to the menu.
- Given a person who has "vegetarian" in their profile and a recipe without the "vegetarian" tag but with other tags, when the recipe is added to the menu, then a yellow warning names that person and "vegetarian", and the recipe is added.
- Given a recipe tagged with every restriction in both profiles, when it is added to the menu, then no warning is shown.
- Given a person who edits their own profile, when they add or remove a restriction, then the change is saved in their profile only.
- Given profiles with restrictions, when the user applies the "suitable for everyone in the household" filter, then only the recipes tagged with every restriction in both profiles are shown.

### Errors

- A person cannot edit the profile of the other person.
- A restriction outside the fixed list cannot be entered.

### Edge cases

- Given both profiles are empty, when any recipe is added to the menu, then no warning is shown, including recipes without tags.
- Given a recipe without tags and at least one profile with restrictions, when it is added to the menu, then a neutral warning says that it was not checked, and the recipe is added.
- Given a recipe without tags and at least one profile with restrictions, when the user applies the "suitable for everyone" filter, then that recipe is not shown.
- Given both profiles are empty, when the user applies the "suitable for everyone" filter, then all recipes are shown.
- Given a "vegan" recipe without the "vegetarian" tag and a person who is vegetarian, when it is added to the menu, then a yellow warning for "vegetarian" is shown, because tags do not imply others.
- Given a recipe that conflicts with restrictions of both people, when it is added, then the user sees a warning for each person and restriction, each in its own colour.
- Given a recipe that conflicts with several restrictions of one person, when it is added, then each restriction appears in the warning, in red or yellow according to its type.
- Given a recipe already in the menu, when a profile or the recipe tags change, then the next time the menu is opened its warnings are recalculated, and the menu itself keeps its recipes.

## Out of scope

- Free-text restrictions.
- Detecting restrictions from the ingredients of a recipe; only the tags count.
- Tags that imply other tags.
- Who can change the tags of a recipe after it is created: left to "Shared recipe book".
- The colour of the neutral "not checked" warning.
- Guests and meals with people outside the household.
- Blocking a recipe from being added to the menu.
- Food dislikes or preferences that are not an allergy or a diet; more than two people per household.
- Dietary warnings on each recipe of the recipe book.
- Changes to the shopping list (#39) or to the rest of the menu planning.

## Confirmed decisions

- Each person has their own profile and edits only their own.
- Fixed list of six restrictions; free text out of scope.
- Allergies are strict (red); diets are preference (yellow).
- New profile is empty and produces no warnings.
- Recipe tags set by the person who creates the recipe; untagged recipe is "not checked" with a neutral warning; only tags count.
- Warning on adding a recipe to the menu, naming the person and the restriction; it never blocks.
- Warnings are recalculated when the menu is opened after a profile change; menus already planned are not changed.
- The recipe list can be filtered by "suitable for everyone in the household".
- Guests and people outside the household are out of scope.
- Round 3 proposals (tags do not imply others; editing of tags and colour of the neutral warning out of scope; meaning of the filter; no warnings in the recipe book; neutral warning only if a profile has a restriction) were confirmed with "Yes, close the story and mark it ready", after the proposals were listed in the previous message.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- "Plan the weekly menu" is where the warnings appear; "Shared recipe book" is where the tags and the filter live. Who edits a recipe's tags after creation is decided there. Their content is not known (titles only).
