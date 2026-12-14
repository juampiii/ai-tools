# Record dietary restrictions per person and warn about conflicting recipes

**Work item:** #57
**Status:** Needs refinement

## User story
As a household member, I want to record my dietary restrictions in my own profile and be warned when I add a recipe to the weekly menu that conflicts with anyone's profile, so that nobody cooks a recipe they cannot eat without having been warned first.

## Context and problem
Work item #57 has only a title and no description. The goal is that nobody cooks a recipe they cannot eat without having been warned beforehand. Each household member has their own diet profile. Recipes carry tags for the restrictions they respect. When a recipe is added to the weekly menu, the user is warned about conflicts with the profiles of the two people.

## Business rules
- The people are the members of the household. Each one has their own diet profile and only they can edit it.
- A profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy.
- Allergies are strict, and their warning is shown in red.
- Diets are preferences, and their warning is shown in yellow.
- A recipe carries tags with the restrictions it respects. The person who creates the recipe assigns the tags.
- Only the recipe tags count when checking for conflicts.
- The warning appears when a recipe is added to the weekly menu and conflicts with the profile of either of the two people.
- The warning states the person and the restriction.
- The warning only informs. It never blocks, and the recipe can still be added.
- If a recipe conflicts with both people, one warning is shown for each person and restriction in conflict. Each warning has its own color, depending on whether it is an allergy or a diet.
- A recipe with no tags counts as "not checked" and shows a neutral warning saying it has not been checked.
- A new profile is empty, so it generates no warnings.
- When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened. Menus that are already planned do not change.

## Acceptance criteria
### Happy path
- Given a household member with an empty diet profile, when they select restrictions from the fixed list in their own profile, then the profile shows those restrictions.
- Given a recipe whose tags conflict with an allergy in one person's profile, when the user adds it to the weekly menu, then a red warning shows that person and the allergy, and the recipe is added to the menu.
- Given a recipe whose tags conflict with a diet in one person's profile, when the user adds it to the weekly menu, then a yellow warning shows that person and the diet, and the recipe is added to the menu.
- Given a recipe that conflicts with the profiles of both people, when the user adds it to the weekly menu, then one warning is shown for each person and restriction in conflict, each in the color of its type (red for allergy, yellow for diet).
- Given a person's profile changed after a recipe was added to the current menu, when the menu is next opened, then its warnings are recalculated.
- Given a menu that is already planned, when a profile changes, then that menu's warnings do not change.

### Edge cases
- Given a recipe with no tags, when the user adds it to the weekly menu, then a neutral warning says the recipe has not been checked, and the recipe is added.
- Given a person with an empty profile, when the user adds a recipe to the weekly menu, then no warning is generated for that person.
- Given a person who is not the owner of a diet profile, when they try to edit it, then they cannot edit it.

## Out of scope
- Free text in the profile.
- Detecting restrictions from a recipe's ingredients (only tags count).
- Guests, and meals with people from outside the household.
- Whether the creator of a recipe can edit its tags after creating it, and whether the warnings of a recipe already on the menu are recalculated if its tags change.
- What happens to a person's diet profile and to the warnings of the menus where they appeared when they leave the household.
- What happens to a recipe's tags and to the warnings of the menus where it was when the recipe is deleted.
- The rule for when a recipe conflicts with a person.
- The definition of the "current menu" (whose warnings are recalculated when it is opened after a profile change) and of "already planned menus" (which do not change), and the difference between the two.

## Confirmed decisions
- Actors and roles: each household member has their own diet profile, and only they can edit it. A recipe carries tags with the restrictions it respects, and the person who creates the recipe assigns them. When a recipe is added to the weekly menu and conflicts with the profile of either of the two people, the user sees a warning that states the person and the restriction. The recipe can still be added, and the warning never blocks.
- Who the people are: the people are the household members. Each has their own diet profile and can only edit their own. Guests and meals with people from outside the household are out of scope.
- Restriction types: the profile has restrictions chosen from a fixed list: vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy. Free text is out of scope. Allergies are strict (the warning is shown in red) and diets are preferences (the warning is shown in yellow).
- When and to whom to warn: the warning appears when a recipe is added to the weekly menu and conflicts with the profile of either of the two people. It states the person and the restriction, and the recipe can still be added. When a profile changes, the warnings of the current menu are recalculated the next time the menu is opened, and menus that are already planned do not change.
- Benefit: success is that nobody cooks a recipe they cannot eat without having been warned first.
- How the business will know it works: success is that nobody cooks a recipe they cannot eat without having been warned first.
- Scope of this first version: in scope is a profile with restrictions from a fixed list (vegetarian, vegan, gluten-free, lactose-free, nut allergy and shellfish allergy). When a recipe is added to the weekly menu and conflicts with the profile of either of the two people, the user sees a warning that states the person and the restriction. The warning only informs, and the recipe can still be added. Out of scope are free text, detecting restrictions from ingredients (only tags count), and guests or meals with people from outside the household.
- Recipe without tags or empty profile: a recipe without tags counts as "not checked" and shows a neutral warning saying it has not been checked. A new profile is empty, so it generates no warnings.
- Recipe in conflict with both people: one warning is shown for each person and restriction in conflict, each with its color depending on whether it is an allergy or a diet.

## Open questions
- Which rule decides when a recipe conflicts with a person? This rule was left out of scope, but it is the core of the story: without it, it is not known when a warning is shown.
- Does a recipe tagged only "vegetarian" conflict with a vegan person?
- Does a recipe without the "gluten-free" tag conflict with a gluten-free person?
- What happens if a recipe meets only some of a person's restrictions?
- Which basic conflict rule should be decided so that the story makes sense?
