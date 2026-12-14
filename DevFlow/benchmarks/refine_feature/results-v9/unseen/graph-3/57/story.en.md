# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a member of a two-person household, I want to record my dietary restrictions in my own profile and be warned when a recipe added to the weekly menu conflicts with anyone's profile, so that nobody cooks a recipe they cannot eat without having been warned first.

## Context and problem
- Two people (the owner and their partner) share one household and speak Spanish.
- They keep recipes in a shared recipe book and plan the week's menu from it.
- Some recipes are not suitable for one of them (an allergy, a diet).
- The goal is that nobody cooks a recipe they cannot eat without having been warned first.

## Business rules
- Each person in the household has their own dietary restrictions profile, and each person edits only their own.
- A person registers restrictions by selecting them from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Allergies are "strict": their warning is shown in red.
- Diets are "preference": their warning is shown in yellow.
- Each recipe carries tags for the restrictions it respects, set by the person who creates the recipe.
- Only the tags count to decide whether a recipe conflicts with a restriction.
- A recipe without tags is "unchecked" and shows a neutral warning that it has not been checked.
- A new profile is empty, so it produces no warnings.
- The warning appears when a recipe is added to the weekly menu. If the recipe conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- The warning is informational only and never blocks: the recipe can still be added to the weekly menu.
- The recipe list can be filtered by "suitable for the whole household".
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not modified.

## Acceptance criteria
### Happy path
- Given a person has selected restrictions from the fixed list in their own profile, when they save the profile, then the profile holds those restrictions.
- Given a recipe conflicts with an allergy in the profile of either person, when a user adds it to the weekly menu, then a red warning shows that person's name and the restriction, and the recipe is added anyway.
- Given a recipe conflicts with a diet in the profile of either person, when a user adds it to the weekly menu, then a yellow warning shows that person's name and the restriction, and the recipe is added anyway.
- Given a recipe has no tags, when a user adds it to the weekly menu, then a neutral warning says the recipe has not been checked, and the recipe is added anyway.
- Given the recipe list, when the user filters by "suitable for the whole household", then the list is filtered accordingly.
- Given a person changes their profile, when the current menu is opened next, then its warnings are recalculated.

### Errors
- No error cases are confirmed.

### Edge cases
- Given a person's profile is new and empty, when a recipe is added to the weekly menu, then no warning is produced for that person.
- Given a menu was already planned, when a profile changes, then that menu is not modified.

## Out of scope
- Free-text restrictions.
- Detecting restrictions from a recipe's ingredients.
- What happens to the restrictions profile, the warnings and the recipes already added to the menu if a person leaves the household or their profile is deleted.
- What the user sees if the restrictions profile cannot be saved, or if the conflict cannot be checked when adding a recipe to the menu.
- Whether the "suitable for the whole household" filter includes or excludes recipes without tags ("unchecked").

## Open questions
- Can a person have several restrictions at once (for example, vegan and nut allergy) or none? Are there consistency rules between them (for example, vegan implying vegetarian and lactose-free)?

## Confirmed decisions
- Each person in the household has their own dietary restrictions profile and edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. Allergies are "strict" (red warning) and diets are "preference" (yellow warning).
- The main benefit is that nobody cooks a recipe they cannot eat without having been warned first.
- The warning appears when a recipe is added to the weekly menu. If the recipe conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added. The recipe list can be filtered by "suitable for the whole household".
- Each recipe carries tags for the restrictions it respects, set by the person who creates the recipe. A recipe without tags is "unchecked" and shows a neutral warning that it has not been checked. Detecting restrictions from ingredients is out of scope; only tags count.
- The warning is informational only and never blocks. The recipe can still be added to the weekly menu, and the warning names the person and the conflicting restriction.
- Success: nobody cooks a recipe they cannot eat without having been warned first. Each person sees the warning with their name and the restriction when adding to the weekly menu a recipe that conflicts with their profile. Allergies are shown in red, diets in yellow, and a recipe without tags shows a neutral warning that it has not been checked.
- Each person edits only their own profile, ticking restrictions from a fixed list (vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy; free text is out of scope). Each recipe carries tags for the restrictions it respects, set by the person who creates the recipe.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened; menus already planned are not modified.
- Allergies are "strict" (red warning) and diets are "preference" (yellow warning). A recipe without tags counts as "unchecked" and shows a neutral warning that it has not been checked. A new profile is empty, so it produces no warnings. When a recipe added to the weekly menu conflicts with the profile of either person, the warning names the person and the restriction, and the recipe can still be added.
- When a recipe added to the weekly menu conflicts with the profile of either person, the user sees a warning that names the person and the restriction; the recipe can still be added (the warning never blocks).
