# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a two-person household (owner or partner), I want to record the meals we cook and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem
This item belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone, often in the kitchen. A planned menu assigns recipes to days of the week (lunch and dinner). The work item has only a title, so the household has no way to remember what it cooked or how much each person liked it.

## Business rules
- Both people in the household can record cooked meals and rate them.
- Either person can mark a planned meal as cooked. Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date.
- Each person gives their own rating from 1 to 5 stars. The history shows both ratings separately, with no average.
- A rating is optional. A person can change their own rating at any time but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- The history shows the most recent meals first and keeps everything, with no time limit.
- Either person can delete a history entry that was recorded by mistake. Its ratings and notes are deleted with it.
- If a recipe is deleted from the recipe book later, its past entries stay in the history with the name the recipe had.

## Acceptance criteria
### Happy path
- Given a planned meal on the weekly menu, when either person marks it as cooked, then it appears in the history.
- Given a recipe that exists in the recipe book and a past date, when either person records it as cooked on that date, then it appears in the history even if it was not on the menu.
- Given several cooked meals in the history, when a person opens the history, then the most recent meals are shown first and no entries are dropped because of age.
- Given a cooked meal in the history, when a person rates it from 1 to 5 stars, then their rating is saved and shown separately from the other person's rating, with no average.
- Given a cooked meal that the person has already rated, when they change their own rating, then the new rating replaces the old one and the other person's rating is unchanged.
- Given a cooked meal in the history, when a person adds a note of up to 200 characters, then the note is saved for that person on that meal.
- Given a history entry recorded by mistake, when either person deletes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a future date, when a person tries to record a meal as cooked, then the meal is not recorded and a message explains that only meals that have already been cooked can be recorded.
- Given a recipe that does not exist in the recipe book, when a person tries to record it as cooked, then the meal is not recorded.

### Edge cases
- Given a cooked meal that nobody has rated, when the history is viewed, then the entry still appears, because a rating is optional.
- Given a history entry whose recipe is later deleted from the recipe book, when the history is viewed, then the entry remains with the name the recipe had.
- Given a cooked meal, when one person views it, then they can change only their own rating and never the other person's.

## Out of scope
- What happens to a person's ratings and notes and to the household history if one of the two people leaves the household.
- Whether a single record or two should remain when both people mark the same planned meal as cooked at the same time, or when one marks it and the other had already recorded it by hand.
- Viewing recipe details from the history, and filtering or searching it (by recipe or by rating), beyond the date-ordered list.
- What the person sees in the history when one of them has not yet rated a meal or left a note, and what they see when the history is empty.
- Whether the history shows the old or the new name when a recipe is renamed or modified in the recipe book.
- Whether a history entry is kept when the weekly menu it came from is changed or deleted, and whether deleting a history entry makes the meal show as pending again on the menu.
- Any change to the weekly menu (for example, showing the meal as done) or to the shopping list (for example, deducting ingredients) when a meal is marked as cooked.
- Whether the date of a recorded meal can be changed, or whether the entry must be deleted and recorded again to correct it.
- Whether each person can edit or delete their own note after saving it, and remove a rating already given so that the meal becomes unrated again.
- What the person sees when they try to save a note longer than 200 characters.
- What the person sees when saving a meal, a rating or a note fails, and whether what they had written is kept so they can retry.
- Meal suggestions: using the history and ratings to suggest meals for the week. This item only covers recording, viewing and rating what was cooked.

## Open questions
- Can the same recipe be recorded more than once on the same day (for example, at lunch and at dinner)? Is there a maximum number of recorded meals per day?

## Confirmed decisions
- Both people in the household can record cooked meals and rate them.
- Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. A rating is optional, and a person can change their own rating at any time but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- Success is: the household can easily remember what they cooked recently and which meals they both liked.
- The history shows the most recent meals first and keeps everything, with no time limit.
- Meal suggestions are out of scope. This item only covers recording, viewing and rating what was cooked.
- A meal cannot be recorded with a future date. A message explains that only meals that have already been cooked can be recorded.
- Either person can delete a history entry that was recorded by mistake, and its ratings and notes are deleted with it.
- If a recipe is deleted from the recipe book later, its past entries stay in the history with the name the recipe had.
- A meal can only be recorded if the recipe exists in the recipe book.
