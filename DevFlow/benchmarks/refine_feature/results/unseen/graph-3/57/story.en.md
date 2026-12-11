# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a member of a two-person household, I want to record my dietary restrictions and be warned when I add a conflicting recipe to the weekly menu, so that nobody cooks a recipe they cannot eat without having been warned first.

## Context and problem
The owner and their partner share one household and keep recipes in a shared recipe book. They plan the week's menu from that book. Some recipes are not suitable for one of them because of an allergy or a diet. Today nothing warns them, so someone could cook a recipe they cannot eat. This story is part of epic #44, "Eating safely and well".

## Business rules
- Each person in the household has their own dietary restrictions profile, and each person can edit only their own.
- A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. A person can have several restrictions.
- Allergies are "strict" and their warning is shown in red. Diets are "preference" and their warning is shown in yellow.
- Each recipe carries tags for the restrictions it respects. The person who creates the recipe assigns the tags.
- A recipe with no tags is "not checked" and shows a neutral warning.
- Only tags determine a conflict.
- A new profile is empty and produces no warnings.
- The warning appears when a recipe is added to the weekly menu and conflicts with the profile of either person.
- The warning shows the name of the affected person and the conflicting restriction. It is shown to the user who adds the recipe.
- The warning only informs and never blocks. The recipe can always be added to the menu.
- The recipe list can be filtered by "suitable for the whole family".
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.

## Acceptance criteria
### Happy path
- Given a person with a profile, when they choose restrictions from the fixed list and save, then their profile holds those restrictions.
- Given a person who is creating a recipe, when they assign tags for the restrictions it respects, then the recipe carries those tags.
- Given a recipe that conflicts with the profile of either person, when a user adds it to the weekly menu, then they see a warning with the affected person's name and the conflicting restriction, and the recipe is still added to the menu.
- Given the recipe list, when the user filters by "suitable for the whole family", then the list is filtered accordingly.

### Edge cases
- Given a conflict with an allergy, when the warning is shown, then it is red.
- Given a conflict with a diet, when the warning is shown, then it is yellow.
- Given a recipe that conflicts with both people, when it is added to the menu, then the user sees a warning that names each affected person and their restriction.
- Given a recipe that conflicts with several restrictions of one person, when it is added to the menu, then the user sees a warning that names that person and the conflicting restrictions.
- Given a recipe that conflicts with an allergy and a diet at once, when it is added to the menu, then the user sees a warning that names the person and the restriction for each conflict.
- Given a recipe with no tags, when it is added to the menu, then a neutral "not checked" warning is shown and the recipe is still added.
- Given a person who has not filled in their profile, when a recipe is added to the menu, then no warning is generated for that person.
- Given a person who changes their profile, when the current menu is next opened, then its warnings are recalculated.
- Given a menu that is already planned, when a profile changes, then that menu is not modified.
- Given a person, when they try to edit the profile of the other person, then they cannot.

## Out of scope
- Free-text restrictions.
- Detecting restrictions from a recipe's ingredients. Only tags count.
- Guests and meals with people from outside the household.
- The shopping list (#39). Only the recipe book and the weekly menu are in scope.
- What the user sees when the warning cannot be checked (for example, the other person's profile does not load) or when saving the restrictions profile fails, and whether the recipe can still be added in those cases.
- The language of the interface, tags and warnings.
- Whether each person can see their partner's restrictions outside the warning.
- Who can modify a recipe's tags after it is created.
- Who can delete a recipe from the recipe book, and what happens to weekly menus that already include it.
- What happens to a person's profile, the recipes they created and the planned menus if one of the two people leaves the household.
- How a recipe with partial tags is treated (for example, "gluten-free" but with no mention of "lactose-free"), as "not checked" or as a conflict.
- Whether a vegan person sees a conflict with a recipe tagged only as vegetarian.

## Confirmed decisions
- Each person in the household has their own dietary restrictions profile and can edit only their own.
- A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- Allergies are "strict" (red warning) and diets are "preference" (yellow warning).
- Each recipe carries tags for the restrictions it respects, assigned by the person who creates the recipe. A recipe with no tags is "not checked" and shows a neutral warning. Detecting restrictions from ingredients is out of scope, and only tags count.
- The warning appears when a recipe is added to the weekly menu and conflicts with the profile of either person. It shows the person's name and the restriction. Untagged recipes show a neutral "not checked" warning.
- The recipe list can be filtered by "suitable for the whole family".
- The warning only informs and never blocks. The recipe can still be added to the menu. The user who adds the recipe sees it, with the affected person's name and the conflicting restriction.
- The benefit sought is that nobody cooks a recipe they cannot eat without having been warned first. This is also the situation people must be able to check to know the feature works.
- In scope are the recipe book and the weekly menu. Detecting restrictions from ingredients, and guests and meals with people from outside the household, are out of scope.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.
- A new profile is empty and generates no warnings.
- When a recipe is added to the weekly menu and conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added, because the warning never blocks.
