# Generate a shopping list from the weekly menu

**Work item:** #39
**Status:** Ready for technical planning

## User story
As a member of the household (the owner or their partner), I want to generate a shopping list from the recipes in the planned weekly menu, so that we no longer have to work out by hand what to buy.

## Context and problem
The owner and their partner share one household and speak Spanish. They keep recipes, plan the week's menu and use a shopping list on a phone in the supermarket. Today both of them work out by hand what needs to be bought. Recipe ingredients have a name, an optional quantity and an optional unit. A line such as "sal al gusto" has no number. This story covers generating the list from the weekly menu. It is part of epic #33, "Shared household meal planning and shopping".

The feature meets its goal when the two people stop calculating by hand what to buy.

## Business rules
- Both household members (the owner and their partner) can generate the list, with the same permissions.
- The list is shared, so both members see the same list.
- The list is generated from all the recipes of the planned week.
- The same ingredient from different recipes is added up into one line if the unit is the same.
- If the units differ, the ingredient appears on separate lines, with no unit conversion.
- An ingredient without a quantity (for example, "sal al gusto") appears only once, without a number.
- If the menu changes after the list is generated, the list is regenerated on request.
- When the list is regenerated, items already marked as purchased are kept.
- A purchased item stays marked as purchased even if its ingredient is no longer in the menu.

## Acceptance criteria
### Happy path
- Given a planned week with recipes, when either household member generates the shopping list, then the list covers all the recipes of that week.
- Given the same ingredient appears in several recipes with the same unit, when the list is generated, then it appears on a single line with the quantities added up.
- Given a list has been generated, when the other household member opens it, then they see the same list.
- Given the menu changed after the list was generated, when a member requests regeneration, then the list is rebuilt from the current menu.

### Errors
- Given the weekly menu is empty, when a member tries to generate the list, then they see a message saying there is nothing to generate.

### Edge cases
- Given the same ingredient appears in different recipes with different units, when the list is generated, then it appears on separate lines, one per unit, with no conversion.
- Given an ingredient has no quantity (for example, "sal al gusto"), when the list is generated, then it appears only once, without a number.
- Given some items are marked as purchased, when the list is regenerated, then those items stay marked as purchased.
- Given an item is marked as purchased and its ingredient is no longer in the menu, when the list is regenerated, then the item stays marked as purchased.

## Out of scope
- Adding products by hand, marking items as purchased and emptying the list (covered in #40).
- Subtracting what is already at home.
- Regenerating when a purchased item changes quantity (for example, 2 already bought and now 3 needed): the behavior is not defined in this story.
- Keeping or replacing products added by hand (#40) when the list is regenerated: not defined in this story.
- Showing an ingredient that appears with a quantity in one recipe and without one in another (for example, "sal 1 cucharada" and "sal al gusto"): not defined in this story.
- Counting the ingredients of a recipe planned several times in the same week: not defined in this story.
- Treating ingredients written slightly differently ("tomate" / "Tomates") as the same or as different: not defined in this story.
- Choosing a week other than the current planned week, and whether a list for another week replaces the previous one: not defined in this story.
- What the person sees when the list cannot be generated or regenerated for reasons other than an empty menu (for example, a generation failure or recipes in the menu that no longer exist): not defined in this story.

## Confirmed decisions
- Both household members (the owner and their partner) can generate the list, with the same permissions. The list is shared, so both see the same one.
- The list is generated from all the recipes of the planned week. Identical ingredients from different recipes are added into one line if the unit is the same. If the units differ, they appear on separate lines, without conversion. Ingredients without a quantity (for example, "sal al gusto") appear only once, without a number.
- Today the two people work out by hand what to buy. The feature saves them that work.
- They will know the feature meets its goal when they stop calculating by hand what to buy. Specifically, the list must cover all the recipes of the week, with repeated ingredients added up (same unit), different units on separate lines and ingredients without a quantity only once. If the menu is empty, they see a message saying there is nothing to generate.
- This story includes generating the list from the weekly menu. If the menu changes afterwards, the list is regenerated on request and items already marked as purchased are kept. Adding products by hand, marking items as purchased and emptying the list are out of scope (in #40). Subtracting what is already at home is also out of scope.
- When the list is regenerated after a menu change, a product already marked as purchased stays marked as purchased even if its ingredient is no longer in the menu, because purchased products are kept when the list is regenerated.
