# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a member of a two-person household, I want to record my dietary restrictions and be warned when a recipe added to the weekly menu conflicts with either person's restrictions, so that nobody cooks a recipe they cannot eat without being warned first.

## Context and problem
This item belongs to epic #44, "Eating safely and well". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them, for example because of an allergy or a diet. Today there is no way to record this or to be warned about it.

## Business rules
- Each person in the household has their own dietary restrictions profile and can edit only their own.
- Allergies and diets can be recorded for each person.
- Restrictions are chosen from a fixed list of six: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- A person can register several restrictions from that list.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe defines the tags.
- Recipe tags use the same fixed list of six restrictions.
- Only tags count when deciding whether a recipe conflicts. Restrictions are not detected from ingredients.
- A recipe without tags counts as "not checked" and shows a neutral warning saying it has not been checked.
- A new profile is empty, so it produces no warnings.
- The warning appears when a recipe is added to the weekly menu.
- If the recipe conflicts with the profile of either person, the warning names the person and the restriction.
- The warning never blocks. The recipe can still be added to the weekly menu.
- The recipe list can be filtered by "suitable for everyone in the household".
- When a profile is changed, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.

## Acceptance criteria
### Happy path
- Given a person in the household, when they open their dietary restrictions profile and select one or more restrictions from the fixed list, then those restrictions are saved in their profile.
- Given a recipe tagged with the restrictions it respects, when a user adds it to the weekly menu and it conflicts with a restriction in either person's profile, then a warning is shown that names the person and the restriction.
- Given a warning is shown for a conflicting recipe, when the user confirms adding it, then the recipe is added to the weekly menu.
- Given the recipe list, when the user applies the filter "suitable for everyone in the household", then the list is filtered by that criterion.
- Given a person has changed their profile, when the menu is opened next, then the warnings of the current menu are recalculated.

### Edge cases
- Given a person whose profile is new and empty, when a recipe is added to the weekly menu, then no warning is produced for that person.
- Given a recipe without tags, when it is added to the weekly menu, then a neutral warning says that the recipe has not been checked, and the recipe is still added.
- Given a person has changed their profile, when the menu is opened, then menus that are already planned are not modified.
- Given a person tries to edit the profile of the other person, then they cannot, because each person can edit only their own.

## Out of scope
- Free text for restrictions.
- Detecting restrictions from a recipe's ingredients (only tags count).
- Guests and meals with people from outside the household.
- Warnings on the shopping list (#39).
- Warnings when viewing a recipe in the recipe book.
- Deciding whether a recipe tagged vegan also counts as suitable for vegetarians and lactose-free, or whether each tag is marked separately.
- What happens to a person's restrictions and to the tags of the recipes they created when that person leaves the household or their profile is deleted.
- Whether the warning of a recipe already on the weekly menu is updated or stays as it was when the recipe's tags change.
- Whether untagged ("not checked") recipes appear in the "suitable for everyone in the household" filter.
- Who can change a recipe's restriction tags after it is created: only the person who created it or either person in the household.

## Confirmed decisions
- Each person in the household has their own dietary restrictions profile and can edit only their own.
- Allergies and diets can be recorded for each person.
- The main benefit is that nobody cooks a recipe they cannot eat without being warned first. If a recipe added to the weekly menu conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added, because the warning never blocks.
- The warning appears when a recipe is added to the weekly menu. In addition, the recipe list can be filtered by "suitable for everyone in the household".
- The system only warns and lets the user continue. The warning never blocks, so the recipe can still be added to the weekly menu.
- A recipe carries tags for the restrictions it respects, defined by the person who creates the recipe. A recipe without tags is considered "not checked" and shows a neutral warning saying it has not been checked. Detecting restrictions from ingredients is out of scope, and only tags count.
- The feature meets its goal if nobody cooks a recipe they cannot eat without being warned first. When a recipe that conflicts with the profile of either person is added to the weekly menu, the user sees a warning that names the person and the restriction, and the recipe can still be added.
- In scope: profiles with restrictions chosen from a fixed list (vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy). Out of scope: free text, detecting restrictions from ingredients (only tags count), and guests or meals with people from outside the household.
- Each person can register several restrictions from the fixed list of six, and recipe tags use that same list.
- When a profile is changed, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, a warning names the person and the restriction. The recipe can still be added, because the warning never blocks. A new profile is empty, so it produces no warnings.
- A recipe without tags counts as "not checked" and shows a neutral warning saying it has not been checked. When a recipe is added to the weekly menu and it conflicts with the profile of either person, a warning names the person and the restriction. The recipe can still be added, because the warning never blocks.
- No warning is shown on the shopping list (#39) or when viewing a recipe in the recipe book. Those cases are out of scope. The only warning is when a recipe is added to the weekly menu, plus the filter in the recipe list.

## Open questions
- When a recipe added to the weekly menu conflicts with both people, or with several restrictions of the same person, are all the warnings shown separately, each with the person and the restriction?
