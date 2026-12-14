# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As a member of the household (the owner or their partner), I want to record my own dietary restrictions and be warned when a recipe I add to the weekly menu conflicts with the restrictions of either of us, so that we plan meals that are safe for both.

> Role, capability and benefit come from the title, the epic and the confirmed answers. Final wording is confirmed when the story is closed.

## Context and problem

- From epic #44, "Eating safely and well": two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book and plan the week's menu from it. Some recipes are not suitable for one of them (an allergy, a diet).
- From work item #57: the description contains only the title.
- Today there is no way to say who cannot eat what, so an unsuitable recipe is only noticed by memory or by chance.

## Business rules

1. Each person of the household has their own dietary profile, and each person edits only their own.
2. A profile holds restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is not allowed.
3. Nut allergy and shellfish allergy are "strict"; their warning is shown in red. Vegetarian, vegan, gluten-free and lactose-free are "preference"; their warning is shown in yellow.
4. A recipe carries tags for the restrictions it respects. The person who creates the recipe sets them. Restrictions are not detected from the ingredients; only the tags count.
5. A recipe without tags counts as "not checked" and shows a neutral warning saying it was not checked.
6. For each restriction in a person's profile, a tagged recipe that lacks the matching tag is a conflict for that person.
7. If neither person has any restriction, no warning is shown, not even "not checked".
8. When a recipe is added to the weekly menu and it conflicts with the profile of either person, the user sees a warning that names the person and the restriction.
9. A warning never blocks: the recipe can still be added to the menu.
10. No restriction implies another. A recipe is checked only against the tags it literally carries (for example, a vegan recipe must also carry "vegetarian" to suit a vegetarian).
11. The recipe list can be filtered by "suitable for everyone in the household".
12. A new profile is empty, and an empty profile produces no warnings.
13. The menu of the current week is recalculated from the current profiles and tags each time it is opened. Menus of past weeks are never changed.

## Acceptance criteria

Based on confirmed rules only. Criteria for the filter, for warnings that coexist and for setting tags are missing until open questions 1 to 3 are resolved.

### Happy path

- Given a profile with "nut allergy" and a recipe whose tags do not include it, when the recipe is added to the weekly menu, then a red warning names that person and "nut allergy", and the recipe is still added.
- Given a profile with "vegetarian" and a recipe whose tags do not include it, when the recipe is added to the weekly menu, then a yellow warning names that person and "vegetarian", and the recipe is still added.
- Given a recipe whose tags cover every restriction of both profiles, when it is added to the weekly menu, then no warning is shown.

### Errors

- Given a person tries to edit the profile of the other person, then the system does not allow it.

### Edge cases

- Given a recipe without tags and at least one restriction in either profile, when it is added to the weekly menu, then a neutral warning says that the recipe was not checked, and the recipe is still added.
- Given neither profile has restrictions, when any recipe is added to the weekly menu, then no warning is shown.
- Given a recipe that conflicts with both people, when it is added to the weekly menu, then a warning is shown for each person and restriction involved.
- Given a profile changes, when the menu of the current week is opened next, then its warnings reflect the current profiles and tags; the menus of past weeks stay as they were.

## Out of scope

- Free-text restrictions.
- Detecting restrictions from the ingredients of a recipe.
- Warnings in the recipe book itself (the filter in rule 11 is not a warning), the shopping list (#39) and recipe creation beyond setting the tags (see open question 3 for the tags).
- Implication between restrictions (for example vegan implying vegetarian).

## Confirmed decisions

- Round 1: own profile edited only by its owner; fixed list of six restrictions; red for allergies and yellow for diets; tags set by the creator; "not checked" neutral warning; the warning appears when adding to the menu and never blocks.
- Round 2, replies 1, 3 and 5: a missing tag is a conflict; no restrictions means no warning; recipe-book warnings, the shopping list and recipe creation beyond tags are out of scope.

- Round 3, reply 1: implication between restrictions is out of scope, so tags are read literally (rule 10). This is my reading of "out of scope for now"; correct it if you meant something else.
- Round 3, reply 3: the filter "suitable for everyone in the household" is part of the story (rule 11); its exact meaning is still open.

- Round 4, reply 2: a new profile is empty and produces no warnings (rule 12).
- Round 5, reply 1 ("ok"): the menu of the current week is recalculated from the current profiles and tags each time it is opened; menus of past weeks are never changed (rule 13).

## Pending proposals

None. Proposals 2 to 4 of the previous round got "out of scope for now" or a repeated rule, which conflicts with earlier decisions or does not answer them. They are now open questions.

## Open questions

All of these block closing, because they change the rules or the scope.

1. **Filter and its meaning.** Rule 11 says the recipe list can be filtered by "suitable for everyone in the household" (you confirmed it twice). The latest reply to the question about its meaning is "out of scope for now". Which of these did you mean?
   a. The filter stays in this story, and only its detailed meaning is left for later. Then I need at least the basic rule. Proposal, pending confirmation: suitable means no conflict for either person, and recipes "not checked" are excluded.
   b. The filter leaves this story. Then I remove rule 11.
2. **Warnings that coexist.** The latest reply to the question about red and yellow warnings together is "out of scope for now". A recipe can still trigger both at once, so the story needs some rule. Proposal, pending confirmation: all warnings that apply are shown, each in its own colour. Do you confirm it, or do you want another behaviour?
3. **Setting tags.** The reply repeats that the creator sets the tags. It does not say whether the ability to set them belongs to this story or to "Shared recipe book". Proposal, pending confirmation: it belongs to this story, because without tags nothing can be checked.

## Dependencies

- "Shared recipe book": recipes, their tags and the recipe list where the filter appears. See open questions 1 and 3.
- "Plan the weekly menu": the warning appears when a recipe is added to the menu.
- #39 "Generate a shopping list from the weekly menu": out of scope; listed only to avoid overlap.
