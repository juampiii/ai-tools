# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a member of the household, I want to record my dietary restrictions and be warned when a recipe conflicts with the restrictions of either person, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them (an allergy, a diet). Today nothing warns them about this. This story belongs to epic #44, "Eating safely and well".

## Business rules
- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- A new profile is empty, so it produces no warnings.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- Allergies are "strict" and their warning is shown in red. Diets are "preference" and their warning is shown in yellow.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- The warning never blocks. The recipe can still be added.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
- The recipe list can be filtered by "suitable for everyone in the household".

## Acceptance criteria
### Happy path
- Given a person has chosen restrictions from the fixed list in their own profile, when they save the profile, then those restrictions are stored in that person's profile only.
- Given a recipe tagged with the restrictions it respects conflicts with a person's profile, when a user adds the recipe to the weekly menu, then a warning names that person and the restriction, and the recipe is still added.
- Given the conflicting restriction is an allergy, when the warning is shown, then it is shown in red.
- Given the conflicting restriction is a diet, when the warning is shown, then it is shown in yellow.
- Given the recipe list, when the user filters by "suitable for everyone in the household", then the list shows the recipes suitable for everyone in the household.
- Given a profile has changed, when the menu is opened next, then the warnings of the current menu are recalculated and menus already planned are not changed.

### Edge cases
- Given a recipe has no tags, when it is added to the weekly menu, then a neutral warning shows that it was not checked, and the recipe is still added.
- Given a person's profile is new and empty, when a recipe is added to the weekly menu, then that profile produces no warnings.

## Out of scope
- What happens to a person's restrictions, and to the warnings that depended on them, when that person leaves the household or deletes their profile.
- Whether each person can see the other's restrictions only through the warning or can also view the other's full profile.
- How a recipe that conflicts with both people, or with an allergy and a diet at once, is presented: one warning or several, and the color when both are present.
- Whether a vegan tag also counts as suitable for vegetarians, and how gluten-free and lactose-free relate. Each restriction is not defined as depending on another.
- The shopping list (#39).
- The warning when viewing a recipe in the recipe book. The warning applies when adding to the menu and in the recipe list filter.
- Defining which menu is the "current" one and which is an "already planned" one, and whether recalculation also applies when a recipe's tags change.
- Free-text restrictions.

## Confirmed decisions
- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- Allergies are "strict" (the warning is shown in red) and diets are "preference" (the warning is shown in yellow).
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added (the warning never blocks).
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- The recipe list can be filtered by "suitable for everyone in the household".
- Success is: nobody cooks a recipe they cannot eat without being warned beforehand.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
- A new profile is empty, so it produces no warnings.

## Open questions
- Una vez creada una receta, ¿quién puede cambiar o quitar sus etiquetas de restricciones: solo la persona que la creó o cualquiera de las dos personas del hogar?
