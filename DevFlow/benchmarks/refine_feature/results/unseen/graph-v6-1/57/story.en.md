# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a member of a two-person household that plans its weekly menu from a shared recipe book, I want to record my dietary restrictions in my own profile and be warned when I add a recipe that conflicts with either person's restrictions, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them, because of an allergy or a diet. Today there is no way to record these restrictions or to be warned about a conflicting recipe. This story belongs to epic #44, "Eating safely and well".

## Business rules
- Each person has their own dietary profile and edits only their own restrictions. Nobody edits the other person's restrictions.
- A profile can hold several restrictions at once. They are chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy, shellfish allergy.
- A new profile is empty and generates no warnings.
- Severity depends on the restriction:
  - Nut allergy and shellfish allergy are strict. Their warning is shown in red.
  - Vegetarian, vegan, gluten-free and lactose-free are preference. Their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets the tags.
- A recipe without tags is "not checked". It shows a neutral warning that it was not checked.
- The warning appears when a recipe is added to the weekly menu and conflicts with either person's profile.
- The warning names the person and the restriction.
- The warning never blocks. The recipe can always still be added.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.

## Acceptance criteria
### Happy path
- Given a person with an empty profile, when they open their dietary profile, then no restrictions are selected and they can choose any of the six restrictions from the fixed list.
- Given a person editing their own profile, when they select several restrictions from the list and save, then the profile holds all of them.
- Given a person's profile with the nut allergy and a recipe that has tags but not the one for nut allergy, when the recipe is added to the weekly menu, then a red warning naming that person and the nut allergy is shown and the recipe is still added.
- Given a person's profile with a preference restriction such as gluten-free and a recipe that has tags but not the one for gluten-free, when the recipe is added to the weekly menu, then a yellow warning naming that person and the restriction is shown and the recipe is still added.
- Given a recipe that conflicts with the profile of either person, when it is added to the weekly menu, then the user sees a warning that names the person and the restriction, and the addition is not blocked.
- Given a recipe without tags, when it is added to the weekly menu, then a neutral warning that the recipe was not checked is shown and the recipe is still added.

### Edge cases
- Given a person who has not registered any restriction, when any recipe is added to the weekly menu, then that profile generates no warnings.
- Given a person who changes or removes a restriction in their profile, when the current weekly menu is opened next, then its warnings are recalculated.
- Given a person who changes their profile, when a menu that was already planned is viewed, then it is not modified.
- Given one person, when they try to edit the other person's restrictions, then they cannot, because each person edits only their own profile.

## Out of scope
- The shopping list generated from the weekly menu (#39).
- Who can modify the tags of an already created recipe, and what happens to its tags and to its presence in the weekly menu when the recipe is edited or deleted.
- Deciding whether a recipe tagged only as vegan suits a vegetarian person, or the reverse.
- How warnings are presented when a recipe conflicts with both people or with several restrictions of one person: one warning per conflict or a single combined one, and whether strict (red) and preference (yellow) conflicts are shown together or only the most serious.
- What the person sees if the restriction profile cannot be saved or a recipe's warning cannot be calculated, and how they learn that the warning could not be calculated.
- Free-text restrictions.
- Detecting restrictions automatically from a recipe's ingredients.

## Confirmed decisions
- Each person has their own dietary profile and edits only their own. Nobody edits the other person's restrictions.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy, shellfish allergy. A profile can hold several at once. Free text is out of scope.
- Nut allergy and shellfish allergy are strict (warning shown in red). Vegetarian, vegan, gluten-free and lactose-free are preference (warning shown in yellow).
- A recipe carries tags for the restrictions it respects, set by the person who creates it. Detecting restrictions from ingredients is out of scope.
- A recipe without tags is "not checked" and shows a neutral warning that it was not checked.
- The warning appears when a recipe is added to the weekly menu and conflicts with either person's profile.
- The user sees a warning naming the person and the restriction, and the recipe can still be added. The warning never blocks.
- A new profile is empty, so it generates no warnings.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned are not modified.
- Success is: nobody cooks a recipe they cannot eat without being warned beforehand.
