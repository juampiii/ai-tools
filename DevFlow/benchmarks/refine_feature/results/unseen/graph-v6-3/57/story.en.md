# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a member of a two-person household, I want to record my dietary restrictions and be warned when a recipe added to the weekly menu conflicts with either person's profile, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
This item belongs to epic #44, "Eating safely and well". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them because of an allergy or a diet. Today nothing warns them when such a recipe is planned.

## Business rules
- Each person has their own dietary profile, and each person edits only their own profile.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Allergies are "strict" and their warning is shown in red. Diets are "preference" and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets the tags.
- Only the tags count when checking a recipe.
- The warning is shown when a recipe is added to the weekly menu and conflicts with either person's profile. It names the person and the restriction.
- The warning never blocks. The recipe can always be added.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- A new profile is empty, so it produces no warnings.
- The recipe list can be filtered by "suitable for everyone in the household".

## Acceptance criteria
### Happy path
- Given a person has an empty profile, when they open it, then no restrictions are set and no warnings are produced for them.
- Given a person is editing a profile, when they choose restrictions, then they can only pick from vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Given a person opens the other person's profile, when they try to edit it, then they cannot, because each person edits only their own profile.
- Given a recipe conflicts with an allergy in either person's profile, when it is added to the weekly menu, then a red warning names the person and the allergy, and the recipe is added.
- Given a recipe conflicts with a diet in either person's profile, when it is added to the weekly menu, then a yellow warning names the person and the diet, and the recipe is added.
- Given the recipe list, when the user filters by "suitable for everyone in the household", then the list is filtered accordingly.

### Edge cases
- Given a recipe has no tags, when it is added to the weekly menu, then a neutral warning says it was not checked, and the recipe is added.

## Out of scope
- What the user sees when the dietary profile cannot be saved.
- Whether a recipe tagged vegan is considered suitable for a vegetarian person.
- Whether the warnings of a weekly menu are updated when the tags of a recipe already in that menu change.
- Any change to the shopping list (#39), and any warnings when browsing recipes in the shared recipe book (apart from the filter).
- How untagged recipes are treated in the "suitable for everyone in the household" filter.
- Free-text restrictions.
- Detecting restrictions from a recipe's ingredients.
- Guests and meals with people outside the household.

## Confirmed decisions
- Each person has their own dietary profile, and each person edits only their own profile.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- Allergies are "strict" (warning shown in red) and diets are "preference" (warning shown in yellow).
- Detecting restrictions from a recipe's ingredients is out of scope. Only the tags count.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- The warning is shown when a recipe is added to the weekly menu and it conflicts with either person's profile. It names the person and the restriction.
- The recipe can still be added. The warning never blocks.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- The main goal is that nobody cooks a recipe they cannot eat without being warned beforehand. Saving time when planning the menu is not mentioned.
- Scope is the weekly-menu warning. Guests and meals with people outside the household are out of scope.
- The recipe list can be filtered by "suitable for everyone in the household", and this filter is part of this story.
- A new profile is empty, so it produces no warnings.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.

## Open questions
- Cuando una receta choca con varias restricciones (de ambas personas, o una alergia y una dieta de la misma persona), ¿se muestra un aviso separado por cada restricción, cada uno con su color, o un único aviso combinado? Si fuera combinado, ¿qué color prevalece?
- Las decisiones sobre qué ocurre al cambiar un perfil son ambiguas: se recalculan los avisos del menú actual al abrirlo, pero los menús ya planificados no cambian. Falta aclarar qué se entiende por «menú actual» frente a «menús ya planificados».
