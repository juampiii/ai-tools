# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a member of a two-person household, I want to record my dietary restrictions in my own profile and be warned when I add a conflicting recipe to the weekly menu, so that nobody cooks a recipe they cannot eat without having been warned first.

## Context and problem
- Two people (the owner and their partner) share one household and speak Spanish.
- They keep recipes in a shared recipe book and plan the week's menu from it.
- Some recipes are not suitable for one of them (an allergy, a diet).
- Success means that nobody cooks a recipe they cannot eat without having been warned first.

## Business rules
- Each person in the household has their own dietary restriction profile and can edit only their own.
- A profile accepts restrictions from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- A person can select several restrictions at the same time from the fixed list, for example an allergy and a diet.
- Allergies are strict (red warning). Diets are preferences (yellow warning).
- Each recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- A recipe without tags is considered "unchecked" and shows a neutral warning.
- A new profile is empty, so it generates no conflict warnings.
- The warning appears when a recipe is added to the weekly menu, if it conflicts with the profile of either person. It shows the person and the restriction.
- One warning is shown for each conflicting person and restriction, each in its own color: red for an allergy, yellow for a diet.
- The warning never blocks: the recipe can still be added.
- The recipe list can be filtered by "suitable for the whole household".
- The shopping list and the recipe book browsing do not show restriction warnings. The recipe book only offers the "suitable for the whole household" filter.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.

## Acceptance criteria
### Happy path
- Given a person is in their own profile, when they select one or more restrictions from the fixed list, then the restrictions are saved in their profile.
- Given a recipe conflicts with a restriction in a person's profile, when it is added to the weekly menu, then a warning showing that person and the restriction is displayed and the recipe is added anyway.
- Given a restriction is an allergy, when its warning is displayed, then it is red.
- Given a restriction is a diet, when its warning is displayed, then it is yellow.
- Given a recipe conflicts with both people, or with an allergy and a diet of the same person, when it is added to the weekly menu, then one warning is shown for each conflicting person and restriction, each in its own color.
- Given the recipe list, when the "suitable for the whole household" filter is applied, then the list is filtered accordingly.
- Given a person changes their profile, when the current menu is next opened, then its warnings are recalculated.

### Errors
- Given a person is viewing the other person's profile, when they try to edit it, then the edit is not allowed, because each person can edit only their own profile.

### Edge cases
- Given a recipe has no tags, when it is added to the weekly menu, then the neutral "unchecked" warning is shown, even if neither person has restrictions.
- Given a person has a new, empty profile, when a recipe is added to the weekly menu, then no conflict warning is generated for that person.
- Given a menu was already planned, when a profile changes, then that menu is not modified.
- Given the shopping list or the recipe book browsing, when they are displayed, then they show no restriction warnings.

## Out of scope
- Free-text restrictions.
- Detecting restrictions from a recipe's ingredients; only tags count.
- Guests and meals with people from outside the household.
- Who can change a recipe's tags after it is created (only the creator or either person).
- Whether the warning of a recipe already in the weekly menu is recalculated when its tags change.

## Open questions
- When is a recipe considered to conflict with a person? For example, if a person is vegetarian and the recipe only has the "gluten-free" tag, is it warned as a conflict or as "unchecked"? Does a "vegan" recipe count as suitable for a vegetarian person and for a "lactose-free" person?
- What is the difference between the "current menu", whose warnings are recalculated when a profile changes, and the "already planned menus", which are not modified? Which weeks or menus fall into each case?

## Confirmed decisions
- Each person in the household has their own dietary restriction profile and can edit only their own.
- The profile accepts restrictions from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. Allergies are strict (red warning) and diets are preferences (yellow warning).
- Success is that nobody cooks a recipe they cannot eat without having been warned first.
- The warning appears when a recipe is added to the weekly menu if it conflicts with the profile of either person. It shows the person and the restriction. The warning never blocks: the recipe can still be added. The recipe list can be filtered by "suitable for the whole household".
- Each recipe carries tags for the restrictions it respects, set by the person who creates the recipe. A recipe without tags is considered "unchecked" and shows a neutral warning. Detecting restrictions from ingredients is out of scope: only tags count.
- The warning only informs and does not prevent adding the recipe to the weekly menu. Detecting restrictions from ingredients is out of scope: only tags count. Guests and meals with people from outside the household are out of scope.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.
- When a recipe conflicts with both people at once, or with an allergy and a diet of the same person, one warning is shown for each conflicting person and restriction, each in its own color: red for an allergy and yellow for a diet.
- The warning appears only when adding a recipe to the weekly menu; the shopping list and the recipe book browsing show no restriction warnings. The recipe book only offers the "suitable for the whole household" filter.
- Each recipe carries tags for the restrictions it respects, and the person who creates the recipe sets them.
- Each person can select several restrictions at the same time from the fixed list, for example an allergy and a diet.
- A recipe without tags counts as "unchecked" and shows the neutral warning. A new profile is empty, so it generates no conflict warnings.
