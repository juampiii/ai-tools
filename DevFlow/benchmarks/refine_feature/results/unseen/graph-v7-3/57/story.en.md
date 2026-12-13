# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a member of the household, I want to record my dietary restrictions and be warned when a recipe added to the weekly menu conflicts with them, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
This story belongs to epic #44, "Eating safely and well". Two people, the owner and their partner, share one household. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them, because of an allergy or a diet. Today nothing warns them before they plan such a recipe.

## Business rules
- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- A new profile is empty, so it produces no warnings.
- Allergies are "strict", and their warning is shown in red.
- Diets are "preference", and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- Only the tags count when checking a recipe.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- The warning never blocks. The recipe can still be added.
- Warnings appear only when a recipe is added to the weekly menu.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
- The recipe list can be filtered by "suitable for everyone in the household".

## Acceptance criteria
### Happy path
- Given a person has chosen restrictions from the fixed list in their own profile, when they save it, then the profile holds those restrictions and the other person's profile is unchanged.
- Given a person has a restriction in their profile and a recipe has tags that do not respect it, when the recipe is added to the weekly menu, then the user sees a warning that names the person and the restriction.
- Given a recipe conflicts with a person's allergy, when the warning is shown, then it is red.
- Given a recipe conflicts with a person's diet, when the warning is shown, then it is yellow.
- Given a recipe conflicts with the profile of either person, when it is added to the weekly menu, then the recipe is added anyway.
- Given the recipe list, when the user filters by "suitable for everyone in the household", then the list is filtered by that criterion.

### Edge cases
- Given a person's profile is new and empty, when a recipe is added to the weekly menu, then that profile produces no warnings.
- Given a recipe has no tags, when it is added to the weekly menu, then the user sees a neutral warning that the recipe was not checked.
- Given a person changes their profile, when the weekly menu is next opened, then the warnings of the current menu are recalculated.
- Given menus were already planned, when a profile changes, then those menus are not changed.

## Out of scope
- What happens to already planned recipes and their warnings if a person leaves the household or their profile is deleted.
- What the user sees if the profile or a recipe's tags cannot be saved, or if the conflict cannot be checked when adding the recipe to the menu, and whether the recipe can still be added in that case.
- Whether a recipe tagged vegan counts as suitable for a vegetarian person, and whether a recipe tagged only vegetarian conflicts with a vegan person.
- Whether the warnings, the names of the restrictions in the fixed list and the texts of the feature must be shown in Spanish.
- How the "suitable for everyone in the household" filter treats untagged ("not checked") recipes and recipes with only a preference (diet) conflict, including whether they are included or excluded.
- Free-text restrictions.
- Detecting restrictions from a recipe's ingredients.
- Guests and meals with people outside the household.

## Confirmed decisions
- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- Allergies are "strict" (the warning is shown in red) and diets are "preference" (the warning is shown in yellow).
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- Detecting restrictions from the ingredients of a recipe is out of scope. Only the tags count.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added (the warning never blocks).
- Success is: nobody cooks a recipe they cannot eat without being warned beforehand.
- Guests and meals with people outside the household are out of scope.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
- A new profile is empty, so it produces no warnings.
- Warnings appear only when a recipe is added to the weekly menu and it conflicts with the profile of either person.
- The recipe list can be filtered by "suitable for everyone in the household".

## Open questions
- If a recipe has tags but lacks the tag for one of a person's restrictions (e.g. it is tagged only "gluten-free" and someone has a nut allergy), does it count as a conflict with that person? Is a warning shown for each person and each unmet restriction?
- After a recipe is created, can the other person in the household change its tags, or only the person who created it? Who tags the recipes that already exist without tags in the shared recipe book?
- If a recipe has no tags, is the neutral "not checked" warning always shown, even when neither person has restrictions? And if a person does have restrictions, is only the neutral warning shown, or also a warning per person and restriction?
