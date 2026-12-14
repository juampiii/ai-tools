# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Ready for technical planning

## User story
As a member of the household, I want to keep a shared history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals both of us liked.

## Context and problem
The household wants to remember what it cooked recently and which meals both people liked. The history is shared by the whole household, so both people see the same history. Success means the household can easily remember what it cooked recently and which meals both of them liked.

## Business rules
- The meal history is shared by the whole household. Both people see the same history.
- Either person can mark a planned meal as cooked.
- Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- Meals cannot be recorded with a future date.
- Each person gives their own rating from 1 to 5 stars.
- The history shows both ratings separately, with no average.
- Rating is optional.
- Each person can change their own rating at any time, but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can delete a history entry that was recorded by mistake. Deleting an entry also deletes its ratings and notes.
- The history is shown from the most recently cooked meal to the oldest.
- The history keeps everything, with no age limit.
- If a recipe is later deleted from the recipe book, its past entries stay in the history under the name the recipe had.

## Acceptance criteria
### Happy path
- Given a planned meal, when either person marks it as cooked, then it appears in the shared history, which both people see.
- Given a recipe that exists in the recipe book but was not on the menu, when either person records it as cooked on a past date, then it appears in the history.
- Given a cooked meal in the history, when a person gives it a rating from 1 to 5 stars, then the history shows that person's rating separately from the other person's rating, with no average.
- Given a cooked meal that a person has already rated, when that person changes their own rating, then the history shows the new rating and the other person's rating is unchanged.
- Given a cooked meal in the history, when a person adds a note of up to 200 characters, then the note is saved with that entry.
- Given several cooked meals, when a person opens the history, then the meals are listed from the most recently cooked to the oldest.
- Given a history entry recorded by mistake, when either person deletes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a person tries to record a meal with a future date, when they submit it, then the meal is not recorded and they see a message explaining that only meals already cooked can be recorded.

### Edge cases
- Given a cooked meal that neither person has rated, when the history is shown, then the entry appears in the history without ratings.
- Given a cooked meal that only one person has rated, when the history is shown, then it shows that person's rating separately and no average.
- Given a history entry whose recipe was later deleted from the recipe book, when the history is shown, then the entry remains with the name the recipe had.
- Given an old entry, when the history is shown, then it is still there, because the history has no age limit.
- Given a person viewing an entry rated by the other person, when they try to change that rating, then it cannot be changed.

## Out of scope
- Deciding which other features belong in this first version (for example comments, photos, sharing with other people, statistics) is not covered.
- What happens to the shared history, and to each person's ratings and notes, if one of the two people leaves the household is not covered.
- Removing a rating already given so that the entry goes back to unrated is not covered. Editing or deleting a note after writing it is not covered.
- Undoing the "cooked" mark without deleting the history entry is not covered. Changing the date of an already recorded entry is not covered.
- The messages shown when recording a meal with a recipe that does not exist, writing a note longer than 200 characters, or giving a rating outside the 1 to 5 range are not covered.
- What happens when one person marks as cooked a planned meal the other has already marked, or when both mark it at the same time (one entry or two), is not covered.
- What happens when one person deletes an entry while the other is rating it or writing a note is not covered.
- Recording the same recipe more than once on the same day (for example at lunch and at dinner), or allowing only one entry per recipe and day, is not covered.
- What happens to a history entry's name, ratings and notes when its recipe is edited in the recipe book after being cooked (for example a name change) is not covered.
- What happens to a history entry, with its ratings and notes, when its meal is removed from the planned menu after being marked as cooked is not covered.

## Confirmed decisions
- The meal history is shared by the whole household. Both people see the same history.
- Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average.
- Rating is optional. Each person can change their own rating at any time, but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can delete a history entry recorded by mistake. The ratings and notes of that entry are deleted with it.
- Success means the household can easily remember what it cooked recently and which meals both of them liked.
- Meals cannot be recorded with a future date. The person sees a message explaining that only meals already cooked can be recorded.
- The history shows the most recent meals first and keeps everything, with no age limit.
- If a recipe is deleted from the recipe book afterwards, its past entries stay in the history under the name the recipe had.
- The history is shown ordered from the most recently cooked meal to the oldest.
