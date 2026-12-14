# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a member of the household, I want to record my dietary restrictions and be warned when a recipe I add to the weekly menu conflicts with the restrictions of either person, so that we can eat safely when planning the week's menu.

## Context and problem
The work item #57 has only a title and no description. It belongs to epic #44, "Eating safely and well".

- Two people (the owner and their partner) share one household and speak Spanish.
- They keep recipes in a shared recipe book and plan the week's menu from it.
- Some recipes are not suitable for one of them, because of an allergy or a diet.

Today nothing warns them when a recipe does not suit one of them. The goal is that nobody cooks a recipe they cannot eat without being warned beforehand.

## Business rules
- Each person of the household has their own dietary profile, and each person edits only their own.
- A new profile is empty, so it produces no warnings.
- The restrictions in a profile are chosen from a closed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Restrictions are of two types: allergy and diet.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- A recipe with tags that do not include a person's restriction counts as a conflict with that person. The tags indicate only the restrictions the recipe respects.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- The warning only informs. It never blocks adding the recipe.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not modified.

## Acceptance criteria
### Happy path
- Given a person has a dietary profile, when they choose restrictions from the closed list, then those restrictions are saved in their own profile.
- Given a recipe tagged with the restrictions it respects, when it is added to the weekly menu and it respects the restrictions of both people, then no warning is shown.
- Given a recipe that conflicts with a restriction in one person's profile, when it is added to the weekly menu, then a warning names that person and the restriction, and the recipe is added anyway.

### Edge cases
- Given a recipe without tags, when it is added to the weekly menu, then a neutral warning says it was not checked, and the recipe is added anyway.
- Given a recipe with tags that do not include a person's restriction (for example, tagged vegetarian while the person has a nut allergy), when it is added to the weekly menu, then it counts as a conflict with that person and a warning names the person and the restriction.
- Given a person with an empty profile (a new profile), when a recipe is added to the weekly menu, then that person produces no warning.
- Given a person changes their profile, when the current menu is next opened, then its warnings are recalculated, and menus already planned are not modified.
- Given a person wants to edit the profile of the other person, when they try to do so, then they cannot, because each person edits only their own profile.

## Out of scope
- The shopping list (#39) and the other sibling features (weekly menu, shared recipe book). Only recording restrictions and warning about recipes are covered here.
- What happens to a person's profile and restrictions if the person leaves the household.
- Changing or removing a recipe's tags after the recipe is created, and who may do it.
- Recalculating the warnings of the current menu when the tags of a recipe already in it change.

## Confirmed decisions
- Each person of the household has their own dietary profile, and each person edits only their own.
- Restrictions of two types can be recorded: allergy and diet.
- A recipe carries tags for the restrictions it respects, and the person who creates the recipe sets them. A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- Detecting restrictions from the ingredients of a recipe is out of scope. Only the tags count.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction. The recipe can still be added, because the warning never blocks.
- The expected benefit is eating safely when planning the week's menu, avoiding recipes that do not suit one of the two people.
- Success is that nobody cooks a recipe they cannot eat without being warned beforehand.
- The system only warns about the conflict and does not prevent using the recipe. The warning indicates which person is affected.
- The restrictions in a profile are chosen from a closed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not modified.
- A recipe with tags that do not include a person's restriction counts as a conflict with that person, because the tags indicate only the restrictions the recipe respects.
- A new profile is empty, so it produces no warnings.

## Open questions
- Can a person have several restrictions in their profile at the same time, and can a recipe have several tags? Is there a maximum in either case?
- If a recipe conflicts with both people, or with several restrictions of the same person, is a single warning shown that covers everything, or one warning per person and restriction?
- If the recipe has no tags ("not checked") but a person's profile is empty, is the neutral warning that it was not checked still shown, or is no warning shown for that person?
