# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a member of a household that shares a recipe book, I want to record my own dietary restrictions and be warned when a recipe I add to the weekly menu conflicts with mine or my partner's, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them because of an allergy or a diet. Today nothing warns them before such a recipe is cooked. This story belongs to epic #44, "Eating safely and well".

## Business rules
- Each household member has their own dietary profile, and each person edits only their own profile.
- A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is not accepted.
- A new profile is empty and produces no warnings.
- Allergies (nut allergy, shellfish allergy) are "strict" and their warning is shown in red.
- Diets (vegetarian, vegan, gluten-free, lactose-free) are "preference" and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- Only tags decide whether a recipe conflicts. Restrictions are not detected from recipe ingredients.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- When a recipe is added to the weekly menu and it conflicts with either person's profile, the user sees a warning that names the person and the restriction.
- The warning never blocks. The recipe can still be added to the menu.
- The recipe list can be filtered by "suitable for everyone in the household".
- When a profile changes, the current menu's warnings are recalculated the next time the menu is opened. Menus already planned are not changed.

## Acceptance criteria
### Happy path
- Given a household member with an empty profile, when they choose restrictions from the fixed list and save, then those restrictions are stored in their own profile.
- Given a household member viewing the other person's profile, when they try to change it, then they cannot, because each person edits only their own profile.
- Given a recipe tagged for the restrictions it respects that conflicts with a nut allergy in a person's profile, when it is added to the weekly menu, then a red warning names that person and the nut allergy, and the recipe is added.
- Given a recipe that conflicts with a diet in a person's profile, when it is added to the weekly menu, then a yellow warning names that person and the diet, and the recipe is added.
- Given the recipe list, when the user filters by "suitable for everyone in the household", then the list is filtered accordingly.

### Edge cases
- Given profiles with no restrictions, when any recipe is added to the weekly menu, then no restriction warning is shown.
- Given a recipe without tags, when it is added to the weekly menu, then a neutral warning that it was not checked is shown, and the recipe is added.
- Given a profile that has changed, when the current menu is opened next, then its warnings are recalculated from the updated profile.
- Given menus already planned, when a profile changes, then those menus are not changed.

## Out of scope
- Who can add, change or remove the restriction tags of a recipe after it is created (only the creator, or either person).
- What happens to the warnings of a recipe already on the menu when its tags are edited.
- What the user sees when warnings cannot be checked, or when restrictions or tags cannot be saved.
- Whether the shopping list (#39) shows or takes into account the restriction warnings.
- Whether the shared recipe book shows any warning or tag outside the filter.
- Whether a vegan person is also treated as vegetarian and lactose-free, so that a recipe tagged only "vegetarian" or "lactose-free" warns for them, or whether each restriction is compared only with its exact tag.
- Whether untagged (not checked) recipes appear in or are excluded from the "suitable for everyone in the household" filter results.

## Confirmed decisions
- Each household member has their own dietary profile, and each person edits only their own profile.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- Allergies are "strict" (warning shown in red) and diets are "preference" (warning shown in yellow).
- Success means nobody cooks a recipe they cannot eat without being warned beforehand.
- When a recipe is added to the weekly menu and conflicts with either person's profile, the user sees a warning naming the person and the restriction.
- The warning never blocks. The recipe can still be added.
- The recipe list can be filtered by "suitable for everyone in the household".
- A recipe carries tags for the restrictions it respects, set by the person who creates the recipe.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- Detecting restrictions from recipe ingredients is out of scope. Only tags count.
- When a profile changes, the current menu's warnings are recalculated the next time the menu is opened. Menus already planned are not changed.
- A new profile is empty, so it produces no warnings.
