# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a person of the household, I want to record my dietary restrictions in my own profile and be warned when a recipe added to the weekly menu conflicts with them, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
The work item has only a title. Without a record of each person's dietary restrictions, nothing warns the household when a recipe added to the weekly menu conflicts with what a person can or does not want to eat. The goal is that nobody cooks a recipe they cannot eat without being warned beforehand.

## Business rules
- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Nut allergy and shellfish allergy are "strict", and their warning is shown in red.
- Vegetarian and vegan are "preference", and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- The recipe tags are the same six as the restriction list, one to one.
- Only the tags count when checking a recipe against a profile.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- The warning never blocks. The recipe can still be added.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened.
- Menus already planned are not changed.
- The recipe list can be filtered by "suitable for everyone in the household".

## Acceptance criteria
### Happy path
- Given a person of the household, when they choose restrictions from the fixed list in their own profile, then the profile holds those restrictions.
- Given a person who creates a recipe, when they set its restriction tags, then the recipe carries those tags.
- Given a recipe that conflicts with the profile of either person, when the recipe is added to the weekly menu, then a warning naming the person and the restriction is shown and the recipe is added.
- Given a recipe that conflicts with nut allergy or shellfish allergy, when it is added to the weekly menu, then the warning is shown in red.
- Given a recipe that conflicts with vegetarian or vegan, when it is added to the weekly menu, then the warning is shown in yellow.
- Given the recipe list, when the user applies the filter "suitable for everyone in the household", then the list is filtered by that criterion.

### Errors
- Given that the warning cannot be calculated, when a recipe is added to the weekly menu, then the recipe is added anyway, because the warning never blocks.

### Edge cases
- Given a recipe without tags, when it is added to the weekly menu, then a neutral warning shows that the recipe was not checked.
- Given a profile that has changed, when the current menu is opened next, then its warnings are recalculated.
- Given menus already planned, when a profile changes, then those menus are not changed.
- Given a person other than the profile owner, when they try to edit that profile, then they cannot, because each person edits only their own.

## Out of scope
- Free text for restrictions.
- Guests and meals with people outside the household.
- Detecting restrictions from the ingredients of a recipe.
- How a household is formed and how many people it can have: who creates it, who adds or invites other people, and how a person joins.
- How recipes without tags (not checked) appear in the filter "suitable for everyone in the household".
- Whether gluten-free and lactose-free count as strict or as preference.
- Who can change the tags of a recipe after it is created.

## Confirmed decisions
- Each person of the household has their own dietary profile, and each person edits only their own.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added, because the warning never blocks.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- Success is: nobody cooks a recipe they cannot eat without being warned beforehand.
- Allergies are "strict" (the warning is shown in red) and diets are "preference" (the warning is shown in yellow).
- Nut allergy and shellfish allergy are strict (red warning). Vegetarian and vegan are preference (yellow warning).
- The recipe list can be filtered by "suitable for everyone in the household".
- Guests and meals with people outside the household are out of scope.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- Detecting restrictions from the ingredients of a recipe is out of scope. Only the tags count.
- The tags of a recipe are the same six as the restriction list, one to one.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
- If the warning cannot be calculated, the recipe can still be added, because the warning never blocks.

## Open questions
- When several people or several restrictions conflict with the same recipe, is one warning shown for each, or are they grouped?
- If there is both a strict conflict (red) and a preference conflict (yellow) at the same time, what is shown?
