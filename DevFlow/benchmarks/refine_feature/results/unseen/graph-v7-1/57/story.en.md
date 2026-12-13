# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a member of the household, I want to record my own dietary restrictions and be warned when a recipe I add to the weekly menu conflicts with mine or my partner's, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them because of an allergy or a diet. Today nothing warns them about this when they plan the menu. This story belongs to epic #44, "Eating safely and well".

## Business rules
- Each person of the household has their own dietary profile and edits only their own.
- A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- A profile can hold several restrictions. A new profile is empty and produces no warnings.
- Allergies (nut allergy, shellfish allergy) are "strict", and their warning is shown in red.
- Diets (vegetarian, vegan, gluten-free, lactose-free) are "preference", and their warning is shown in yellow.
- Each recipe carries tags for the restrictions it respects. The person who creates the recipe sets them. Only these tags count.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- A warning is shown for each conflicting restriction and person, so several warnings can appear together, each in its own colour.
- The warning never blocks. The recipe can always be added to the menu, and the person decides.
- A recipe without tags counts as "not checked" and shows a neutral warning saying it was not checked.
- The recipe list can be filtered by "suitable for everyone in the household".
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.

## Acceptance criteria
### Happy path
- Given a person with an empty dietary profile, when they open their profile, then no restrictions are selected and they can choose restrictions from the fixed list (vegetarian, vegan, gluten-free, lactose-free, nut allergy, shellfish allergy).
- Given a person viewing the dietary profiles, when they try to edit, then they can edit only their own profile.
- Given a recipe whose tags do not cover a nut allergy in one person's profile, when it is added to the weekly menu, then a red warning names that person and the nut allergy, and the recipe is still added.
- Given a recipe that conflicts with a diet in one person's profile, when it is added to the weekly menu, then a yellow warning names that person and the diet, and the recipe is still added.
- Given a recipe that conflicts with both people, when it is added to the weekly menu, then a warning is shown for each conflicting person and restriction.
- Given the recipe list, when the user filters by "suitable for everyone in the household", then the list is filtered by that criterion.

### Edge cases
- Given a person with several restrictions in their profile, when a recipe conflicts with more than one of them, then a warning is shown for each conflicting restriction.
- Given warnings of both colours for the same recipe, when it is added to the menu, then each warning keeps its own colour, red for allergies and yellow for diets.
- Given a recipe without tags, when it is added to the weekly menu, then a neutral warning says it was not checked, and the recipe is still added.
- Given a person with an empty profile and a recipe with any tags, when the recipe is added to the menu, then no warning is produced for that person.
- Given a person changes their profile, when the current menu is opened next, then its warnings are recalculated, and menus already planned are not changed.

## Out of scope
- Free-text restrictions in a profile.
- Detecting restrictions from the ingredients of a recipe.
- Guests and meals with people outside the household.
- What happens to a person's restrictions, the associated warnings and the menu history if they leave the household or their profile is deleted.
- Who can change the restriction tags of an existing recipe, and how they are changed or removed.
- Whether one restriction implies another for warning purposes (for example, vegan implying vegetarian).
- Whether a recipe without tags ("not checked") counts as suitable for the "suitable for everyone in the household" filter or is excluded from it.
- What the person sees if saving the dietary profile fails.
- Warning about conflicting recipes in the shopping list generated from the weekly menu (#39).
- Which weeks count as the "current menu" (only the current week) and which as "menus already planned" (future or past weeks).
- Whether the warning of a recipe already in the current menu updates when the recipe's tags change, as it does when a profile changes, or keeps the one shown when it was added.

## Confirmed decisions
- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy, so it can hold several. A new profile is empty and produces no warnings.
- Allergies are "strict" (warning in red). Diets are "preference" (warning in yellow).
- Success is: nobody cooks a recipe they cannot eat without being warned beforehand.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added, because the warning never blocks.
- The recipe list can be filtered by "suitable for everyone in the household".
- Each recipe carries tags for the restrictions it respects, and the person who creates the recipe sets them. Only the tags count.
- A warning is shown for each conflicting restriction and person, so multiple warnings can appear together.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
- Free text, detecting restrictions from recipe ingredients, and guests or meals with people outside the household are out of scope.
