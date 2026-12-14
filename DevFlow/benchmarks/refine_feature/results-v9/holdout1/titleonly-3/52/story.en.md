# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Ready for technical planning

## User story
As a member of a household, I want to keep a shared history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem
The household has no record of the meals it has cooked, so it is hard to remember what was cooked recently and which meals both people liked. The history is shared by the whole household: both people see the same history. Success is that the household can easily remember what they cooked recently and which meals they both liked.

## Business rules
- The meal history is shared by the whole household; both people see the same history.
- Either person can mark a planned meal as cooked.
- Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date.
- Each person gives their own rating from 1 to 5 stars.
- A rating is optional.
- A person can change their own rating at any time, but never the other person's rating.
- The history shows both ratings separately, with no average.
- Each person can add one short note per cooked meal, up to 200 characters.
- The history shows the most recent meals first and keeps everything, with no time limit.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- Either person can remove a history entry that was recorded by mistake. Removing it also removes the ratings and notes of that entry.

## Acceptance criteria
### Happy path
- Given a planned meal, when either person marks it as cooked, then it appears in the shared history, which both people see.
- Given a recipe that exists in the recipe book and was not on the menu, when a person records it as cooked on a past date, then it appears in the history.
- Given a cooked meal in the history, when a person gives it a rating from 1 to 5 stars, then the history shows that person's rating separately from the other person's rating, with no average.
- Given a cooked meal that a person has rated, when that person changes their own rating, then the history shows the new rating.
- Given a cooked meal, when a person adds a note of up to 200 characters, then the note is saved with that meal.
- Given several cooked meals in the history, when a person opens the history, then the most recent meals are shown first and all past entries are kept.
- Given an entry recorded by mistake, when either person removes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a person records a meal, when the date is in the future, then the meal is not recorded and the user sees a message explaining that only meals already cooked can be recorded.

### Edge cases
- Given a cooked meal that has not been rated by one or both people, when the history is shown, then the entry appears without the missing rating or ratings.
- Given a history entry for a recipe, when that recipe is later deleted from the recipe book, then the entry stays in the history with the recipe name it had.
- Given a rating given by the other person, when a person tries to change it, then it cannot be changed.

## Out of scope
- Using ratings to suggest future meals (belongs to sibling story #53).
- What happens to the history, ratings and notes if one of the two people leaves the household or deletes their account.
- Whether the note written by one person is visible to the other person in the history.
- What happens if the same recipe is cooked several times on the same day, and what happens if both people mark the same planned meal as cooked at the same time (one entry or two).
- Which date the history shows if a planned meal is marked as cooked with a date different from the planned one, and what happens to the planned meal.
- Whether existing history entries show the old or the new name if a recipe is renamed.
- The message the user sees if they try to record a meal with a recipe that does not exist in the recipe book, write a note longer than 200 characters, or try to change the other person's rating.

## Confirmed decisions
- The meal history is shared by the whole household; both people see the same history.
- Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date; the user sees a message explaining that only meals already cooked can be recorded.
- Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average.
- A rating is optional, and a person can change their own rating at any time but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- Success is: the household can easily remember what they cooked recently and which meals they both liked.
- The history shows the most recent meals first and keeps everything, with no time limit.
- Using ratings to suggest future meals belongs to sibling story #53 and is out of scope here.
- Either person can remove a history entry that was recorded by mistake, and the ratings and notes of that entry are removed with it.
