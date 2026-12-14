# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a member of a household, I want to record my own dietary restrictions and be warned when a recipe I add to the weekly menu conflicts with anyone's profile, so that nobody cooks a recipe they cannot eat without having been warned beforehand.

## Context and problem
Work item #57 has only a title and no description. Households need a way to know when a recipe added to the weekly menu conflicts with the dietary restrictions of any of their members. Each person in the household has their own dietary profile. Recipes carry tags for the restrictions they respect. These tags are set by the person who creates the recipe. The goal is that nobody cooks a recipe they cannot eat without having been warned beforehand.

## Business rules
- Each person in the household has their own dietary profile and can edit only their own.
- A person cannot edit another person's profile.
- A profile's restrictions are chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Allergies are "strict" and produce a red warning. Diets are "preference" and produce a yellow warning.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- Only tags count to determine a conflict.
- When a recipe added to the weekly menu conflicts with the profile of any person, the user sees a warning that names the person and the restriction.
- The warning never blocks. The recipe can still be added.
- A new profile is empty, so it produces no warnings.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.
- The recipe list can be filtered by "suitable for the whole household".

## Acceptance criteria
### Happy path
- Given a household member has a profile with a restriction, when a user adds a recipe that conflicts with that restriction to the weekly menu, then the user sees a warning naming the person and the restriction.
- Given a recipe conflicts with a person's profile, when the user adds it to the weekly menu, then the recipe is added despite the warning.
- Given a conflict with an allergy, when the warning is shown, then it is red.
- Given a conflict with a diet, when the warning is shown, then it is yellow.
- Given a person is viewing their own profile, when they choose restrictions from the fixed list and save, then the profile contains those restrictions.
- Given the recipe list, when the user filters by "suitable for the whole household", then the list is filtered accordingly.
- Given a person's profile changes, when the weekly menu is next opened, then the warnings of the current menu are recalculated.

### Errors
- Given a person tries to edit another person's profile, when they attempt it, then the edit is not allowed. Only their own profile can be edited.

### Edge cases
- Given a recipe has no tags, when it is added to the weekly menu, then a neutral warning that it was not checked is shown.
- Given a person joins the household, when their profile is created, then it is empty and produces no warnings.
- Given a menu was already planned, when a profile changes, then that planned menu is not modified.

## Out of scope
- Guests and meals with people outside the household.
- Free-text restrictions.
- Detecting restrictions from a recipe's ingredients.
- Whether each person can see the other household members' dietary profiles, or only their own and the warnings that name others.
- The definition of "suitable for the whole household" in the list filter, including whether recipes without tags or tagged with only some restrictions qualify.
- What happens to a person's restrictions and the warnings that name them when they leave the household or their profile is deleted, and who maintains a recipe's tags if its creator changes.
- Whether a person can have several restrictions at once in their profile, and whether any restriction implies others, such as vegan implying vegetarian and lactose-free.

## Open questions
- Can a recipe's tags be changed after it is created, and who can change them? If they are changed on a recipe that is already in the current weekly menu, are its warnings updated? What happens to recipes that existed before this feature (do they stay as not checked until someone tags them)?
- What does the user see if their dietary profile cannot be saved, or if a recipe cannot be checked when it is added to the menu? Is the recipe still allowed to be added?
- When a recipe conflicts with several people or several restrictions at once, are the warnings shown separately or grouped, and which takes precedence between red and yellow? What is shown if the recipe has only some tags (not all of the household's restrictions), or if it has no tags and someone has a strict allergy?

## Confirmed decisions
- Each person in the household has their own dietary profile and can edit only their own.
- When a recipe added to the weekly menu conflicts with the profile of any person, the user sees a warning that names the person and the restriction. The recipe can still be added, because the warning never blocks.
- The profile's restrictions are chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- Allergies are "strict" (red warning) and diets are "preference" (yellow warning).
- Success means that nobody cooks a recipe they cannot eat without having been warned beforehand.
- The recipe list can be filtered by "suitable for the whole household". Guests and meals with people outside the household are out of scope.
- A recipe carries tags for the restrictions it respects, set by the person who creates the recipe.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- Detecting restrictions from ingredients is out of scope. Only tags count.
- A new profile is empty, so it produces no warnings.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.
- A person cannot edit another person's profile. They can only edit their own.
