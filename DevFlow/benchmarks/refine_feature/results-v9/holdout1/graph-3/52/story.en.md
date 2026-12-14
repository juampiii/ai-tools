# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a household (the owner or their partner), I want to keep a history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem
The owner and their partner share one household and use the app mostly on a phone, often in the kitchen. They keep recipes, plan the week's menu (recipes assigned to days of the week, for lunch and dinner) and get a shopping list from it. Today there is no record of what was actually cooked or of how much each person liked it. This story covers only saving and viewing the history and rating the meals. Using the ratings to suggest meals belongs to #53.

## Business rules
- Both the owner and their partner can view the history, record cooked meals and rate them.
- Either person can mark a planned meal as cooked. Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal can be recorded with today's date or a past date, never a future date.
- Each person gives their own rating from 1 to 5 stars. The history shows both ratings separately, with no average.
- A rating is optional.
- A person can change their own rating at any time, but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can remove a history entry that was recorded by mistake. The ratings and notes for that entry are removed with it.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- The history shows the most recent meals first and keeps everything, with no time limit.

## Acceptance criteria
### Happy path
- Given a meal is planned on the weekly menu, when either person marks it as cooked, then it appears in the history.
- Given a recipe exists in the recipe book but was not on the menu, when either person records it as cooked with today's date or a past date, then it appears in the history.
- Given a meal is in the history, when a person rates it from 1 to 5 stars, then their rating is saved and shown separately from the other person's rating, with no average.
- Given a meal is in the history, when a person adds a note of up to 200 characters, then the note is saved for that person on that meal.
- Given a person has rated a meal, when they change their own rating, then the new rating replaces the previous one and the other person's rating is unchanged.
- Given the history has several entries, when either person opens it, then the most recent meals are shown first and all past entries are available.

### Errors
- Given a person tries to record a meal with a future date, when they submit it, then the meal is not recorded and a message explains that only meals that have already been cooked can be recorded.

### Edge cases
- Given a meal has not been marked as cooked, when anyone opens the history, then it does not appear there.
- Given a meal in the history has no rating from a person, when the history is shown, then the meal is still shown without a rating from that person.
- Given a recipe has past entries in the history, when the recipe is deleted from the recipe book, then those entries stay in the history with the recipe name they had.
- Given an entry was recorded by mistake, when either person removes it, then the entry and its ratings and notes are removed.
- Given a meal is in the history, when a person tries to change the other person's rating, then this is not allowed.

## Out of scope
- Using the ratings to suggest meals (covered by #53).
- Whether lunch or dinner must be indicated when recording a cooked meal that was not on the menu, and whether the same recipe can be recorded more than once on the same day or in the same meal (lunch/dinner).
- Correcting the date or the type (lunch/dinner) of a recorded meal, as opposed to deleting the entry and recording it again.
- Whether deleting a history entry that came from the planned menu makes the meal show as planned again on the menu.
- What happens when both people mark the same planned meal as cooked, at the same time or one after the other (for example, whether a single entry is created), and what happens to the history entry if the planned menu is changed or deleted after the meal was marked as cooked.

## Confirmed decisions
- Both the owner and their partner can view the history, record cooked meals and rate them.
- Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- Success is: the household can easily remember what they cooked recently and which meals they both liked.
- This story covers only saving and viewing the history and rating the meals. Using the ratings to suggest meals stays in #53.
- Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average.
- A rating is optional, and a person can change their own rating at any time but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it.
- A meal can be recorded with today's date or a past date, and not with a future date.
- If someone tries to record a meal with a future date, a message is shown explaining that only meals that have already been cooked can be recorded.
- The history shows the most recent meals first and keeps everything, with no time limit.

## Open questions
- Once they are saved, can each person edit or delete their own note and remove their own rating, or can they only change the rating to another one from 1 to 5 stars?
