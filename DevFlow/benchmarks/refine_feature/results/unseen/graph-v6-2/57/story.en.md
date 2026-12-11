# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a member of the household, I want to record my own dietary restrictions and be warned when I add a recipe to the weekly menu that conflicts with either person's profile, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them (an allergy, a diet). Today nothing warns them about this when they plan the menu.

## Business rules
- Each person in the household has their own dietary profile. Each person edits only their own profile.
- A new profile is empty and produces no warnings.
- A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is not allowed.
- Allergies are "strict" and their warning is shown in red. Diets are "preference" and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets the tags. Only the tags count.
- A recipe conflicts with a person when it lacks the tag for any of that person's restrictions, even if it has other tags. The tags show only the restrictions the recipe respects.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- The warning appears only when a recipe is added to the weekly menu. It does not appear when a recipe is viewed in the recipe book.
- The warning names the person and the restriction.
- One warning is shown for each person and restriction in conflict.
- The warning only informs. It never blocks, and the recipe can still be added.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.

## Acceptance criteria
### Happy path
- Given a person has an empty profile, when they edit their profile, then they can choose restrictions from the fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Given a person's profile, when the other person of the household tries to edit it, then they cannot, because each person edits only their own profile.
- Given a recipe that lacks the tag for a nut allergy in one person's profile, when it is added to the weekly menu, then a red warning names that person and the nut allergy, and the recipe is added.
- Given a recipe that lacks the tag for a diet in one person's profile, when it is added to the weekly menu, then a yellow warning names that person and the diet, and the recipe is added.
- Given a recipe that carries the tags for all restrictions of both people, when it is added to the weekly menu, then no conflict warning is shown.

### Edge cases
- Given a recipe without tags, when it is added to the weekly menu, then a neutral warning says the recipe was not checked, and the recipe is added.
- Given a recipe with some tags but not the tag for one of a person's restrictions (for example, tagged gluten-free for a person with a nut allergy), when it is added to the weekly menu, then a warning names that person and that restriction.
- Given a recipe that conflicts with both people, when it is added to the weekly menu, then a warning is shown for each person and restriction in conflict.
- Given one person has a strict conflict (allergy) and a preference conflict (diet) with the same recipe, when it is added to the weekly menu, then a red warning is shown for the allergy and a yellow warning for the diet.
- Given a person has no restrictions registered, when any recipe is added to the weekly menu, then that person generates no warning.
- Given a person adds or removes a restriction in their profile, when the current menu is opened next, then its warnings are recalculated, and menus already planned are not changed.

## Out of scope
- Defining the main benefit expected for the household members.
- Removing a recipe from the weekly menu once it is added, and what happens to a person's profile and to the warnings that depended on it when the person leaves the household.
- What the user sees, and whether they can still add the recipe, when the profile cannot be saved or a recipe's conflict cannot be checked when it is added to the menu.
- How overlapping restrictions are stored when a person marks both vegetarian and vegan (as they are, or one including the other).
- Whether the neutral "not checked" warning is shown once per recipe or once per person.
- Any effect of restrictions or warnings on the shopping list (#39).
- Which menus count as "the current menu" (recalculated when opened) and which count as "already planned" (kept as they are), for example the week in progress compared with future or past weeks.

## Confirmed decisions
- Each person has their own dietary profile and edits only their own. The proposal that both people edit both profiles is rejected.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- Allergies are "strict" (warning shown in red) and diets are "preference" (warning shown in yellow).
- Success means nobody cooks a recipe they cannot eat without being warned beforehand.
- The warning appears when a recipe is added to the weekly menu and it conflicts with the profile of either person. The user sees a warning naming the person and the restriction. The recipe can still be added, and the warning never blocks.
- The warning appears only when the recipe is added to the weekly menu.
- A recipe carries tags for the restrictions it respects, set by the person who creates the recipe. Detecting restrictions from the recipe's ingredients is out of scope. Only the tags count.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- A recipe conflicts with a person when it lacks the tag for any of that person's restrictions, even if it has other tags, because the tags show only the restrictions the recipe respects.
- A new profile is empty, so it produces no warnings.
- One warning is shown for each person and restriction in conflict, in red for an allergy and in yellow for a diet. A person without restrictions generates no warning.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.
