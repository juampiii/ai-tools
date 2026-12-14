# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a member of the household, I want to record my dietary restrictions in my own profile and be warned when a recipe added to the weekly menu conflicts with the profile of either person, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
This work item belongs to epic #44, "Eating safely and well". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them, because of an allergy or a diet. Today nothing warns them about this when they plan the menu.

## Business rules
- Each person of the household has their own dietary profile. Each person edits only their own profile.
- Each person can add and remove their own restrictions whenever they want.
- Restrictions are chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Allergies (nut allergy, shellfish allergy) are "strict". Diets are "preference".
- A new profile has no restrictions, so it produces no warnings.
- A recipe carries tags for the restrictions it respects. The tags correspond to the same six restrictions as the profile list. The person who creates the recipe sets the tags.
- The person who creates a recipe can leave it without tags. A recipe without tags counts as "not checked".
- Only the tags count. Restrictions are not detected from a recipe's ingredients.
- The warning is shown when a recipe is added to the weekly menu. It is not shown when the recipe is viewed in the shared recipe list.
- If the recipe has tags and none matches a restriction of a person, a warning is shown for that person and that restriction.
- One warning is shown for each person and restriction in conflict. The warning names the person and the restriction.
- A warning for an allergy is shown in red. A warning for a diet is shown in yellow.
- A recipe without tags shows a neutral warning saying it was not checked.
- Warnings never block. The system only warns, and the person decides whether to keep the recipe in the menu.
- When a profile changes, the warnings of the current menu are recalculated with the current profiles the next time that menu is opened. Menus already planned for other weeks are not changed.
- The shared recipe list can be filtered by "suitable for everyone in the household".

## Acceptance criteria
### Happy path
- Given a person has registered a restriction from the fixed list in their own profile, when they open their profile, then the restriction is shown there and they can remove it at any time.
- Given a recipe has tags and none matches a restriction of a person in the household, when the recipe is added to the weekly menu, then a warning naming that person and that restriction is shown, and the recipe is added.
- Given the conflicting restriction is an allergy, when the warning is shown, then it is red.
- Given the conflicting restriction is a diet, when the warning is shown, then it is yellow.
- Given a recipe conflicts with several restrictions of one person or with both people, when it is added to the weekly menu, then one warning is shown for each person and restriction in conflict.
- Given a recipe has no tags, when it is added to the weekly menu, then a neutral warning says the recipe was not checked, and the recipe is added.
- Given the shared recipe list, when the user filters by "suitable for everyone in the household", then the list is filtered by that criterion.
- Given a person changes their profile, when the current menu is opened next, then its warnings are recalculated with the current profiles.

### Edge cases
- Given a person has no restrictions registered (for example, a new profile), when a recipe is added to the weekly menu, then that profile produces no warnings.
- Given a recipe is viewed in the shared recipe list, when it conflicts with a profile, then no warning is shown.
- Given a profile changes, when menus already planned for other weeks are opened, then they are not changed.
- Given a person tries to edit the profile of the other person, when they do so, then they cannot, because each person edits only their own profile.

## Out of scope
- The shopping list (#39). Whether it is part of this story is excluded.
- What happens to restrictions and recipe tags when a person leaves the household or when a profile or a recipe is deleted.
- Whether each person can see the other's restrictions beyond the name and restriction shown in a warning.
- The language in which warnings and restriction tags are shown.
- The message the person sees, and what they can do next, when a restriction or a recipe tag cannot be saved.
- Who can change or remove a recipe's tags after it is created (only its creator, or either person).
- A maximum number of restrictions per profile or of tags per recipe, and whether the same restriction can be repeated in a profile or a recipe.
- Which recipes the "suitable for everyone in the household" filter shows: only tagged recipes covering all restrictions of both people, and whether untagged recipes appear.

## Confirmed decisions
- Each person of the household has their own dietary profile, and each person edits only their own.
- Restrictions of type allergy and type diet are registered for each person of the household.
- A recipe carries tags for the restrictions it respects, and the person who creates the recipe sets them. Detecting restrictions from the ingredients of a recipe is out of scope; only the tags count.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added, because the warning never blocks.
- The system only warns about the conflict, and the person decides whether to keep the recipe.
- Success is: nobody cooks a recipe they cannot eat without being warned beforehand.
- Allergies are "strict" (warning shown in red) and diets are "preference" (warning shown in yellow).
- Each profile chooses restrictions from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
- On opening the current menu, its warnings are recalculated with the current profiles. Menus already planned for other weeks are left intact.
- A recipe without tags counts as "not checked" and shows a neutral warning saying it was not checked.
- A new profile has no restrictions, so it produces no warnings.
- The warning is shown when a recipe is added to the weekly menu, not when it is viewed in the shared recipe list. The recipe list can be filtered by "suitable for everyone in the household".
- Each person adds and removes their own restrictions whenever they want. The person who creates a recipe can leave it without tags, and then it counts as "not checked".
- One warning is shown for each person and restriction in conflict: red if it is an allergy and yellow if it is a diet.
- If the recipe has tags and none matches a restriction of the person, a warning is shown for that person and that restriction: red if it is an allergy and yellow if it is a diet.
- Recipe tags correspond to the same six restrictions of the profile's fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Each recipe carries tags for the restrictions it respects, and the person who creates the recipe assigns them.
