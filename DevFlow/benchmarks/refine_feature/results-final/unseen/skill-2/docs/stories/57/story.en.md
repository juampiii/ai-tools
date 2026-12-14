# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57 (no link available; tracker extract provided by the user)
**Status:** Needs refinement

## User story

As a member of the household, I want to record my own dietary restrictions and be warned when a recipe in the weekly menu conflicts with the profile of either person, so that we can eat safely when we plan the week together.

## Context and problem

From the parent epic #44, "Eating safely and well": two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them (an allergy, a diet). The work item #57 has only a title, with no description.

Today nothing tells them which recipes are unsuitable for whom. Expected result: each person has a dietary profile, recipes carry tags for the restrictions they respect, and the household is warned when planning the menu if a recipe conflicts with one of the two profiles.

## Business rules

- Each person of the household has their own dietary profile. Each person edits only their own profile.
- A new profile is empty, and an empty profile produces no warnings.
- A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is not allowed.
- Allergies (nut allergy, shellfish allergy) are "strict". Diets (vegetarian, vegan, gluten-free, lactose-free) are "preference".
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- A recipe without tags counts as "not checked".
- Only the tags count. Restrictions are not detected from the ingredients of a recipe.
- No tag implies another: a "vegan" tag does not make a recipe count as "vegetarian".
- When a recipe is added to the weekly menu, a warning is shown if it conflicts with the profile of either person. The warning names the person and the restriction. A strict conflict is shown in red and a preference conflict in yellow. A recipe that is not checked shows a neutral warning saying that it was not checked.
- A warning never blocks: the recipe can always be added to the menu.
- The warning is shown when adding a recipe to the menu, not when browsing the recipe book.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened, using the current profiles. The recipes already in a menu are never added or removed because of a profile change.

## Acceptance criteria

The criteria about when a tagged recipe conflicts depend on open question 1 and are not final.

### Happy path

- Given a person edits their own profile, when they choose restrictions from the fixed list and save, then the profile shows exactly those restrictions.
- Given a person has a restriction and the recipe conflicts with it, when the recipe is added to the menu, then the warning names the person and the restriction.
- Given a conflict with a nut allergy or a shellfish allergy, when the recipe is added to the menu, then the warning is shown in red.
- Given a conflict with a diet, when the recipe is added to the menu, then the warning is shown in yellow.
- Given a conflict, when the recipe is added to the menu, then it is added anyway.
- Given a profile changes, when the menu is opened next, then its warnings reflect the new profile.

### Errors

- A person tries to edit the profile of the other person: it is not allowed.

### Edge cases

- Given a recipe without tags and a person with at least one restriction, when it is added to the menu, then a neutral warning says it was not checked, and the recipe is added.
- Given both profiles are empty, when any recipe is added, then no warning is shown.
- Given the recipe conflicts with the profiles of both people, when it is added, then the warning names both people and their restrictions.
- Given a recipe tagged only "vegan" and a person who is vegetarian, then the "vegan" tag does not count as "vegetarian" (this follows from the rule that no tag implies another; the resulting warning depends on open question 1).

## Out of scope

- Free-text restrictions.
- Detecting restrictions from the ingredients of a recipe.
- Guests and meals with people outside the household.
- One tag implying another (for example vegan implying vegetarian), for now.
- Changing the tags of a recipe after it is created, for now.
- Warnings when browsing the recipe book.

## Confirmed decisions

- The household has two people, the owner and their partner (from the epic).
- Each person has their own profile and edits only their own (round 1).
- Fixed list of six restrictions; allergies strict (red), diets preference (yellow) (round 1).
- Recipes carry tags set by their creator; no tags means "not checked", with a neutral warning (rounds 1 and 2).
- The warning appears when a recipe is added to the weekly menu, names the person and the restriction, and never blocks (rounds 1 and 2).
- Out of scope: ingredient detection, guests and outside people (round 1).
- Round 2: no tag implies another; changing tags after creation is out of scope for now; an empty profile produces no warnings; profile changes are reflected in the current menu's warnings the next time it is opened; the recipes already in the menu stay as they are (round 3, confirmed with "ok").

## Pending proposals

Round 3 (pending confirmation):

1. **Conflict rule:** a recipe with at least one tag conflicts with a person's restriction when it lacks the tag for that restriction. For example, a recipe tagged only "vegetarian" conflicts with a nut allergy.

## Open questions

1. (Blocks) Is proposal 1 of round 3 the rule? Your last reply repeated that a recipe carries tags for the restrictions it respects, but did not say what happens when a tagged recipe lacks the tag for a person's restriction.

## Dependencies

- "Shared recipe book": recipes need tags, set by their creator.
- "Plan the weekly menu": the warning appears when a recipe is added to the menu and when the menu is opened.
- #39 "Generate a shopping list from the weekly menu": related by theme only; no change is proposed.
