# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a person in a two-person household, I want to record my own dietary restrictions and be warned when I add a conflicting recipe to the weekly menu, so that nobody cooks a recipe they can't eat without being warned first.

## Context and problem
This work item belongs to epic #44, "Eating safely and well". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them, because of an allergy or a diet. Today nothing warns them when such a recipe goes into the menu.

## Business rules
- Each person in the household has their own dietary profile and can edit only their own.
- A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Allergies are "strict" and their warning is shown in red. Diets are "preference" and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets the tags.
- Only the tags count. A recipe with no tags is "not checked" and shows a neutral warning.
- A conflict exists when a recipe is added to the weekly menu and does not respect the profile of either person.
- The warning appears when the recipe is added to the weekly menu. It names the person affected and the restriction.
- The warning only informs. It never blocks adding the recipe.
- If a person has no restrictions registered, no warning is shown for them. A new profile is empty, so it generates no warnings.
- The recipe list can be filtered by "suitable for the whole household".
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.

## Acceptance criteria
### Happy path
- Given a person in the household, when they choose restrictions from the fixed list in their own profile, then the restrictions are saved in their profile.
- Given a recipe whose tags do not respect a restriction in one person's profile, when it is added to the weekly menu, then a warning appears naming that person and the restriction, and the recipe is added anyway.
- Given a recipe that conflicts with an allergy, when it is added to the weekly menu, then the warning is shown in red.
- Given a recipe that conflicts with a diet, when it is added to the weekly menu, then the warning is shown in yellow.
- Given a recipe that conflicts with the profile of either person, when it is added to the weekly menu, then the warning names whichever person is affected, whether it is the user or their partner.
- Given the recipe list, when the user filters by "suitable for the whole household", then the list is filtered accordingly.
- Given a person changes their profile, when the menu is next opened, then the warnings of the current menu are recalculated.

### Edge cases
- Given a person's profile, when someone other than that person tries to edit it, then they cannot, because each person edits only their own profile.
- Given a recipe with no tags, when it is added to the weekly menu, then a neutral "not checked" warning is shown, even if neither person has restrictions registered.
- Given a person with no restrictions registered, when any recipe is added to the weekly menu, then no warning is shown for that person.
- Given a menu already planned, when a person changes their profile, then that menu is not changed.
- Given any warning, when it is shown, then the recipe can still be added to the menu.

## Out of scope
- Defining the concrete benefit the two people are looking for with this feature.
- Defining who can modify a recipe's tags after it is created in the shared recipe book: only its creator or either person.
- Handling equivalences between restrictions. For example, whether a vegan-tagged recipe counts as suitable for vegetarian and lactose-free, or must carry each tag explicitly.
- Deciding what happens to a person's dietary profile if they leave the household: kept, deleted, or ignored in warnings.
- Suggesting ingredient substitutions and applying the restrictions to the shopping list (#39).
- Deciding whether warnings are recalculated when the menu is opened, or the warning from when the recipe was added is kept, after the tags of a recipe already in the weekly menu change.
- Deciding which menus count as the "current menu" (recalculated) and which as "already planned" (keep their warnings) when a person changes their profile. For example, whether only the current week's menu or also future weeks.

## Confirmed decisions
- Each person in the household has their own dietary profile and can edit only their own.
- The profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. Allergies are "strict" (red warning) and diets are "preference" (yellow warning).
- A recipe carries tags with the restrictions it respects, set by whoever creates it. A recipe with no tags is considered "not checked" and shows a neutral warning. Detecting restrictions from ingredients is out of scope; only tags count. A conflict exists when the recipe is added to the weekly menu and does not respect the profile of either person.
- The warning appears when the recipe is added to the weekly menu, if it conflicts with the profile of either person, indicating whom it affects and which restriction. The recipe can still be added, because the warning never blocks. The recipe list can be filtered by "suitable for the whole household".
- Success means nobody cooks a recipe they can't eat without being warned first. This is checked by adding a conflicting recipe to the weekly menu: the warning appears with the person's name and the restriction, and the recipe can still be added.
- The warning only informs and never prevents using the recipe. Out of scope: detecting restrictions from ingredients, and guests or meals with people from outside the household.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened; menus already planned are not changed. When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction; the recipe can still be added (the warning never blocks).
- If a person has no restrictions registered, no warning is shown for them.
- Allergies are "strict" and their warning is shown in red; diets are "preference" and their warning is shown in yellow. When a recipe that conflicts with the profile of either person is added to the weekly menu, a warning is shown that names the person and the restriction. The recipe can still be added, since the warning never blocks.
- A recipe with no tags counts as "not checked" and shows a neutral warning saying it has not been checked, even if neither person has restrictions registered. A new profile is empty, so it generates no warnings.
