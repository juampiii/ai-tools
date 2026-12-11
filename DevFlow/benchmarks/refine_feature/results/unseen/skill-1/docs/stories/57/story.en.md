# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As a member of the household, I want to record my own dietary restrictions and be warned when a recipe added to the weekly menu conflicts with the restrictions of either person, so that nobody cooks a recipe they cannot eat without being warned beforehand.

## Context and problem

From the epic #44, "Eating safely and well" (tracker extract):

- Two people (the owner and their partner) share one household and speak Spanish.
- They keep recipes in a shared recipe book and plan the week's menu from it.
- Some recipes are not suitable for one of them (an allergy, a diet).

The work item #57 has only a title. Sibling items (titles only): "Plan the weekly menu", "Shared recipe book", #39 "Generate a shopping list from the weekly menu".

## Business rules

- Each person of the household has their own dietary profile, and each person edits only their own.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is not allowed.
- A new profile is empty, so it produces no warnings.
- Allergies are "strict" and their warning is shown in red. Diets are "preference" and their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- Only the tags count. The restrictions are never detected from the ingredients of a recipe.
- A recipe without tags counts as "not checked" and shows a neutral warning that it was not checked.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- The warning never blocks: the recipe can still be added to the menu.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.

## Acceptance criteria

Drafted from confirmed decisions only; the conflict rule is still pending (see open questions).

### Happy path

- Given a person with a nut allergy in their profile, when a recipe that conflicts with it is added to the weekly menu, then a red warning names that person and "nut allergy", and the recipe is added anyway.
- Given a person with a restriction of type diet, when a recipe that conflicts with it is added to the menu, then a yellow warning names that person and the restriction, and the recipe is added anyway.
- Given a recipe that respects every restriction of both people, when it is added to the menu, then no warning is shown.
- Given a person of the household, when they edit their profile, then they can choose restrictions from the fixed list and can change only their own profile.

### Errors

- Given a recipe with no tags, when it is added to the menu, then a neutral warning says it was not checked, and the recipe is added anyway.

### Edge cases

- Given a new profile that is empty, when a recipe is added to the menu, then that profile produces no warnings.
- Given a menu already planned, when a profile changes and the menu is opened next, then its warnings reflect the new profile and the recipes in the menu are unchanged.

## Out of scope

Confirmed:

- Detecting restrictions from the ingredients of a recipe (only tags count).
- Free-text restrictions (only the fixed list).
- Guests and meals with people outside the household.
- Editing the tags of a recipe after it is created (for now).

Proposed: see proposal 3.

## Confirmed decisions

- Benefit: nobody cooks a recipe they cannot eat without being warned beforehand.
- Recipe side: tags set by the recipe creator; untagged means "not checked".
- Restrictions come from a fixed list of six; allergies are strict (red), diets are preference (yellow).
- The warning appears when a recipe is added to the weekly menu, names the person and the restriction, and never blocks.
- Profile changes recalculate the warnings of the current menu when it is next opened; planned menus are not changed.
- Each person edits only their own profile. (Replaces the round 2 proposal that either person could edit either profile.)
- A new profile is empty and produces no warnings. I read this as also covering the "not checked" warning: it shows only when at least one person has a restriction. Tell me if that is wrong.
- Guests and people outside the household are out of scope.
- Editing a recipe's tags after it is created is out of scope for now. It is a matter for the shared recipe book. (Replaces round 3 proposal 4.)

## Pending proposals

Round 3, still open (all **pending confirmation**; your last two replies restated earlier decisions and did not answer these, so they stay open):

1. Conflict rule: a recipe that has tags conflicts with a person's restriction when it lacks the matching tag. A recipe tagged "vegan" also respects "vegetarian"; no other tag implies another.
2. Classification: nut allergy and shellfish allergy are strict (red); vegetarian, vegan, gluten-free and lactose-free are preference (yellow).
3. When a recipe conflicts with several restrictions or both people, each conflict gets its own warning with its own colour. Out of scope: generating the shopping list (#39) and suggesting substitutes or alternative recipes.
## Open questions

All of these block closing the story, each with its proposal above.

1. When exactly is a recipe in conflict, and does "vegan" cover "vegetarian"? (Proposal 1.)
2. Are gluten-free and lactose-free "preference"? They can be medical, so they might need to be strict. (Proposal 2.)
3. How are several conflicts shown, and are the shopping list and substitutes out of scope? (Proposal 3.)

## Dependencies

- "Shared recipe book": recipes must carry the restriction tags and let the creator set them.
- "Plan the weekly menu": the warning is shown when adding a recipe to the menu and when the menu is opened.
