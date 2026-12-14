# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57 (no link available; tracker not accessible in this run)
**Status:** Needs refinement

## User story

As a member of the household, I want to record my own dietary restrictions and be warned when a recipe I add to the weekly menu conflicts with the restrictions of either of us, so that we can eat safely without checking every recipe by hand.

## Context and problem

- From the work item #57: only the title is available ("Record dietary restrictions per person and warn about conflicting recipes").
- From the parent epic #44, "Eating safely and well": two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them (an allergy, a diet).
- Sibling items (titles only): "Plan the weekly menu"; "Shared recipe book"; #39 "Generate a shopping list from the weekly menu".

## Business rules

- Each person of the household has their own dietary profile, and each person edits only their own. A new profile is empty and produces no warnings.
- A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is not allowed.
- Nut allergy and shellfish allergy are "strict": their warning is shown in red. Vegetarian, vegan, gluten-free and lactose-free are "preference": their warning is shown in yellow.
- A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them.
- Only the tags count. Detecting restrictions from the ingredients of a recipe is not done. Each tag stands on its own: no tag implies another one.
- A recipe without tags counts as "not checked" and shows a neutral warning saying that it was not checked. That warning is shown only if at least one of the two people has a restriction.
- When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
- The warning never blocks: the recipe can still be added.
- The recipe list can be filtered by "suitable for everyone in the household".
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus already planned are not changed.

## Acceptance criteria

Drafted from the confirmed rules. The user stopped the refinement with three blocking decisions open, so these criteria are incomplete: they must be completed when the open questions are answered.

### Happy path

- Given a person who has "nut allergy" in their profile and a recipe that is tagged but lacks the nut-allergy tag, when the recipe is added to the weekly menu, then a red warning names that person and "nut allergy", and the recipe is added.
- Given a person who has "vegetarian" in their profile and a tagged recipe that lacks the vegetarian tag, when the recipe is added to the weekly menu, then a yellow warning names that person and "vegetarian", and the recipe is added.
- Given both people have conflicts with the same recipe, when it is added to the weekly menu, then the warning names each person and each conflicting restriction.
- Given a recipe tagged with every restriction of both profiles, when it is added to the weekly menu, then no warning is shown.
- Given a person, when they edit their profile, then they can pick restrictions only from the fixed list, and they cannot edit the profile of the other person.
- Given the recipe list, when the user filters by "suitable for everyone in the household", then only the suitable recipes are shown (the exact meaning is pending, see open questions).
- Given a profile changes, when the current menu is opened next, then its warnings reflect the new profile (which menus count as "current" is pending, see open questions).

### Errors

- Given a recipe without tags and at least one person with a restriction, when it is added to the weekly menu, then a neutral warning says the recipe was not checked, and the recipe is added.

### Edge cases

- Given a person with no restrictions in their profile, when any tagged recipe is added to the weekly menu, then no warning about that person is shown.
- Given neither person has restrictions, when a recipe without tags is added to the weekly menu, then no warning is shown.
- Given a "vegan" tag on a recipe and a person with "vegetarian", when the recipe is added to the weekly menu, then the vegan tag does not satisfy vegetarian (each tag stands alone), unless the recipe also has the vegetarian tag.

## Out of scope

Confirmed:

- Free-text restrictions.
- Detecting restrictions from the ingredients of a recipe.
- A tag that implies another one (for example vegan covering vegetarian or lactose-free).
- Changing the tags of a recipe after it is created.
- Guests and meals with people outside the household.
- Warnings on individual recipes while browsing the recipe list (the filter is the only recipe-list feature).
- Suggesting substitutes or alternative recipes.
- Nutritional or calorie tracking.
- Anything about the shopping list (#39).

## Confirmed decisions

- Fixed list of six restrictions; allergies are strict (red) and diets are preference (yellow). Round 1.
- Conflicts are detected only from tags that the recipe's creator sets; a recipe without tags is "not checked" with a neutral warning. Round 1.
- The warning appears when a recipe is added to the weekly menu, names the person and the restriction, and never blocks. Round 1 (the answers to questions 3 and 4 were the same text and were read as one decision).
- Each person has their own profile and edits only their own. Round 1.
- Vegan does not imply other tags; this and editing tags later are out of scope for now. Round 2.
- The recipe list can be filtered by "suitable for everyone in the household". Round 2.
- When a profile changes, the warnings of the current menu are recalculated the next time it is opened; menus already planned are not changed. Round 2.
- A new profile is empty and produces no warnings. The "not checked" warning is shown only when at least one person has a restriction (read from the answer to proposal 4; the user can correct it). Round 2.
- Guests and meals with people outside the household are out of scope. Round 3.
- The filter "suitable for everyone in the household" stays in this story (round 4 answer, resolving the ambiguity of round 3). Its exact meaning is still pending.
- Out of scope: warnings on individual recipes in the list, substitutes, nutritional tracking and the shopping list. Round 4.

## Pending proposals

Round 6, the last one (all pending confirmation; the user stopped before answering). The reply "ok" to proposal 1 in round 5 did not say which option, because no option was marked as the proposal, so it is not counted. The answer to proposal 2 repeated the rule again. The reply "out of scope for now" to proposal 3 gave no definition of the filter.

1. **Partly tagged recipes (blocking, asked in rounds 2, 3 and 4 without a direct answer).** Option A: a recipe with at least one tag is "checked" and conflicts with any restriction of a person whose tag it lacks (yellow or red by type). Option B: no warning. Option C: the neutral "not checked" warning for that restriction only.
2. **Which menus are recalculated (blocking, same).** Option A: the current week and future weeks are recalculated when opened; past weeks keep their warnings. Option B: only the week being planned now. Option C: another definition.
3. **Split the filter into its own story (blocking; proposed by the refiner).** The filter "suitable for everyone in the household" is removed from #57 and refined later as a separate story, so #57 stays small and testable. Alternative: keep it here and define its meaning with the options below. Meaning of the filter if it stays: Option A: it shows only recipes that carry the tag of every restriction of both people; recipes without tags are not shown; if neither person has restrictions, all recipes are shown. Option B: recipes without tags are also shown. Option C: another definition.

## Open questions

All three block closing the story, so its status stays "Needs refinement":

1. How is a recipe with only some tags treated (proposal 1)? It changes when a conflict is shown.
2. What exactly are "the current menu" and "menus already planned" (proposal 2)? It changes which warnings change.
3. The filter is in scope, but its behaviour for recipes without tags and for empty profiles is undefined, and the user postponed it twice. Either define it or move the filter to its own story (proposal 3). Without one of them, the filter cannot be tested and the story cannot be ready.

## Dependencies

- Depends on "Shared recipe book": recipes must carry restriction tags set by their creator, and the recipe list must exist to be filtered.
- Depends on "Plan the weekly menu": the warning appears when adding a recipe to the menu, and the menu is recalculated when opened, so that capability must exist.
