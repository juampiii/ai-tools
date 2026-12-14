# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a member of the household, I want to record my dietary restrictions and be warned when a recipe added to the weekly menu conflicts with mine or my partner's, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them, because of an allergy or a diet. Today nothing warns them about this when they plan the menu.

## Business rules
- Each person in the household has their own dietary profile. Each person edits only their own profile.
- A profile can hold several restrictions, chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- A new profile is empty and produces no warnings.
- Allergies (nut allergy, shellfish allergy) are "strict" and their warning is shown in red. Diets are "preference" and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets the tags.
- Only the tags count. Restrictions are not detected from a recipe's ingredients.
- A recipe that has tags but does not include a person's restriction conflicts with that person.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- The warning appears when a recipe is added to the weekly menu and conflicts with the profile of either person. It names the person and the restriction.
- The warning never blocks. The recipe can still be added.
- When a profile changes, the warnings of the current week's menu are recalculated the next time that menu is opened. Menus of future and past weeks keep the warnings they had.
- The recipe list can be filtered by "suitable for everyone in the household".

## Acceptance criteria
### Happy path
- Given a person in the household, when they choose restrictions from the fixed list in their own profile and save, then the profile holds those restrictions.
- Given a person with a restriction in their profile and a recipe whose tags do not include it, when the recipe is added to the weekly menu, then the user sees a warning naming that person and that restriction, and the recipe is added to the menu.
- Given a conflict with an allergy, when the warning is shown, then it is red.
- Given a conflict with a diet, when the warning is shown, then it is yellow.
- Given a recipe that conflicts with the profile of either person, when it is added to the menu, then it is added anyway and is not blocked.
- Given the recipe list, when the user filters by "suitable for everyone in the household", then the list is filtered by that criterion.

### Edge cases
- Given a recipe without tags, when it is added to the weekly menu, then a neutral warning shows that it was not checked, and the recipe is added.
- Given a person with an empty (new) profile, when a recipe is added to the weekly menu, then that profile produces no warnings.
- Given a person with several restrictions, or a recipe that conflicts with both people, when the recipe is added to the menu, then the warnings name each affected person and restriction.
- Given a person who changes their profile, when the current week's menu is next opened, then its warnings are recalculated.
- Given menus of future weeks already planned, or of past weeks, when a profile changes, then they keep the warnings they had.
- Given a person's profile, when the other person tries to edit it, then they cannot, because each person edits only their own profile.

## Out of scope
- Free-text restrictions.
- Detecting restrictions from a recipe's ingredients.
- Guests, or meals with people outside the household.
- Whether a recipe's tags can be edited after creation, and who can edit them.
- What happens to the warnings of menus that already include a recipe whose creator changes or removes its tags.
- What happens to a person's restrictions and to the warnings of existing menus if that person leaves the household or their profile is deleted.
- Whether a recipe tagged vegan is considered suitable for someone vegetarian.
- Whether the restriction tags field in the recipe form already exists in the shared recipe book or is created as part of this story.
- What the person sees if saving the profile fails or the warnings cannot be calculated when adding a recipe to the menu, and whether the recipe can still be added.
- Whether recipes without tags ("not checked") appear in the "suitable for everyone in the household" filter.
- Whether the person opening the menu is told that the warnings have changed after a recalculation, or simply sees the new warnings.

## Confirmed decisions
- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. A person can have several. Free text is out of scope.
- Allergies are "strict" (warning shown in red) and diets are "preference" (warning shown in yellow).
- Detecting restrictions from a recipe's ingredients is out of scope. Only the tags count.
- Success is: nobody cooks a recipe they cannot eat without being warned beforehand.
- When a recipe is added to the weekly menu and conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added. The warning never blocks.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- A new profile is empty, so it produces no warnings.
- A recipe with tags that does not include the person's restriction conflicts with that person.
- The recipe list can be filtered by "suitable for everyone in the household". This filter is part of this story.
- When a profile changes, only the warnings of the current week's menu are recalculated, the next time it is opened. Future weeks already planned and past weeks keep the warnings they had. Menus already planned are not changed.
- Guests and meals with people outside the household are out of scope.
