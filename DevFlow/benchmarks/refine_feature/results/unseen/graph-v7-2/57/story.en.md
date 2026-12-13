# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a member of the two-person household, I want to record my dietary restrictions in my own profile and be warned when a recipe conflicts with the profile of either of us, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
This work item belongs to epic #44, "Eating safely and well". Two people, the owner and their partner, share one household. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them, because of an allergy or a diet. Today nothing warns them about this when they plan the menu.

## Business rules
- Each person in the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- A new profile is empty, so it produces no warnings.
- Allergies are "strict", and their warning is shown in red.
- Diets are "preference", and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- Only the tags count when checking a recipe.
- A recipe without tags counts as "not checked" and shows a neutral warning saying it was not checked. This includes existing recipes created before this feature, until they are tagged.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- A warning never blocks. The recipe can always still be added.
- The recipe list can be filtered by "suitable for everyone in the household".
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.

## Acceptance criteria
### Happy path
- Given a person has a nut allergy in their profile and a tagged recipe does not carry the tag for it, when a user adds the recipe to the weekly menu, then a red warning naming that person and the nut allergy is shown and the recipe is added to the menu.
- Given a person has a diet (for example vegetarian) in their profile and a tagged recipe does not carry the tag for it, when a user adds the recipe to the weekly menu, then a yellow warning naming that person and the diet is shown and the recipe is added to the menu.
- Given the partner's profile has a restriction that conflicts with a recipe, when the owner adds the recipe to the menu, then the warning names the partner and the restriction.
- Given a person opens their dietary profile, when they choose restrictions from the fixed list and save, then the restrictions are stored in their own profile.
- Given a person views another person's profile, when they try to edit it, then they cannot, because each person edits only their own.
- Given the recipe list, when the user filters by "suitable for everyone in the household", then the list is filtered by that criterion.
- Given a profile has changed, when the current menu is opened, then its warnings are recalculated, and menus already planned are not changed.

### Edge cases
- Given a person has just created their profile and has no restrictions, when a recipe is added to the menu, then no warning is produced for that person.
- Given a recipe has no tags, when it is added to the menu, then a neutral warning saying it was not checked is shown and the recipe is added.
- Given a recipe was created before this feature and has not been tagged, when it is added to the menu, then it counts as "not checked" and shows the neutral warning.
- Given a recipe conflicts with the profile of either person, when it is added to the menu, then the recipe is still added, because the warning never blocks.

## Out of scope
- Whether the names of the restrictions and the warnings are shown in Spanish.
- Changing a recipe's tags after it is created, who can do it, and whether either person can tag old untagged recipes.
- What the person sees and can do next when their profile or a recipe's tags cannot be saved.
- Whether a recipe tagged vegan also counts as suitable for a vegetarian, and any other equivalences between restrictions, such as vegan implying lactose-free.
- Free-text restrictions.
- Detecting restrictions from the ingredients of a recipe.
- Guests and meals with people outside the household.

## Confirmed decisions
- Each person in the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- Allergies are "strict" and their warning is shown in red. Diets are "preference" and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects, and the person who creates the recipe sets them.
- A recipe without tags counts as "not checked" and shows a neutral warning saying it was not checked.
- Detecting restrictions from the ingredients of a recipe is out of scope. Only the tags count.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added, because the warning never blocks.
- The recipe list can be filtered by "suitable for everyone in the household".
- Success is: nobody cooks a recipe they cannot eat without being warned beforehand.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
- A new profile is empty, so it produces no warnings.
- Guests and meals with people outside the household are out of scope.
- Existing recipes without tags count as "not checked" and show the neutral warning until they are tagged.

## Open questions
- ¿Confirmáis que quedan fuera de esta historia el aviso en la lista de la compra (#39), el aviso al consultar el recetario fuera del filtro «apta para todo el hogar» y la propuesta de recetas alternativas? ¿Confirmáis también que el aviso solo aparece al añadir una receta al menú y al abrir el menú?
