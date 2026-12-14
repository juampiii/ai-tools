# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a person of the household, I want to record my own dietary restrictions and be warned when a recipe I add to the weekly menu conflicts with them, so that nobody in the household cooks a recipe they cannot eat, which avoids health risks.

## Context and problem
The work item has no description beyond its title. The goal is to prevent someone in the household from cooking a recipe they cannot eat, because that creates health risks. Each person of the household has their own dietary profile. When a recipe is added to the weekly menu, the system warns the user about conflicts with the profiles. Success means nobody cooks a recipe they cannot eat without being warned beforehand.

## Business rules
- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- A new profile is empty, so it produces no warnings.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- Only the recipe tags count when checking for conflicts.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- The warning never blocks. The recipe can still be added.
- If the recipe conflicts with both people, one warning is shown per person in conflict. Each warning has the person's name and the restriction.
- If a recipe has tags but does not include a restriction of a person, the user is warned of a conflict with that person. The warning names the person and the restriction.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.

## Acceptance criteria
### Happy path
- Given a household person with an empty dietary profile, when they open their profile, then no restrictions are set and no warnings are produced for them.
- Given a person editing their own profile, when they choose restrictions from the fixed list (vegetarian, vegan, gluten-free, lactose-free, nut allergy, shellfish allergy), then those restrictions are saved in their profile.
- Given a recipe whose creator set tags for the restrictions it respects, when the recipe is added to the weekly menu and it conflicts with the profile of one person, then the user sees a warning naming that person and the restriction, and the recipe is added to the menu.
- Given a recipe that conflicts with the profiles of both people, when it is added to the weekly menu, then the user sees one warning per person, each naming the person and the restriction, and the recipe is added.
- Given a person whose profile changes, when the weekly menu is next opened, then the warnings of the current menu are recalculated.

### Edge cases
- Given a recipe with tags that does not include a restriction of a person, when it is added to the weekly menu, then the user sees a conflict warning naming that person and the restriction.
- Given a recipe without tags, when it is added to the weekly menu, then the user sees a neutral warning that the recipe was not checked, and the recipe is added.
- Given a person with an empty profile, when a recipe is added to the weekly menu, then no conflict warning is shown for that person.
- Given menus already planned, when a profile changes, then those planned menus are not changed.
- Given another person of the household, when they try to edit a profile that is not theirs, then the edit is not allowed, because each person edits only their own profile.

## Out of scope
- Free-text restrictions.
- Detecting restrictions from the ingredients of a recipe. Only the tags count.
- Guests, and meals with people outside the household.
- Who, besides the person themselves, can see the restrictions of their profile (only the person edits them).
- What happens to a person's restrictions if their profile is deleted or they stop using the service.
- How many people make up a household and how a person joins it, including whether the limit is two people or more.
- Special treatment of combinations of restrictions, for example whether "vegan" implies "vegetarian" and "lactose-free".
- What the user sees, and whether they can still add the recipe, if the profile restrictions cannot be saved or a recipe cannot be checked when added to the menu.
- Whether warnings are recalculated when the recipe creator changes the recipe's tags after the recipe is already in the weekly menu.

## Confirmed decisions
- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added (the warning never blocks).
- Success is: nobody cooks a recipe they cannot eat without being warned beforehand.
- Out of scope: detecting restrictions from the ingredients of a recipe (only the tags count), and guests or meals with people outside the household.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- The benefit is to prevent someone in the household from cooking a recipe they cannot eat, avoiding health risks.
- A new profile is empty, so it produces no warnings.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
- If a recipe conflicts with both people, one warning is shown per person in conflict, each with the person's name and the restriction.
- If a recipe has tags but does not include a restriction of a person, the user is warned of a conflict with that person, naming them and indicating the restriction.
