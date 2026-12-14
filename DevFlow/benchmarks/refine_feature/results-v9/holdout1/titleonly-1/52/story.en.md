# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a household, I want to keep a shared history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem
The work item has only a title and no description. The household needs a shared record of cooked meals. Each person can rate those meals, so the household can remember what it cooked recently and which meals both people liked.

## Business rules
- The meal history is shared by the whole household. Both people see the same history.
- Either person can mark a planned meal as cooked.
- Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- Meals can only be recorded as cooked today or on a past date, never on a future date.
- Each person gives their own rating from 1 to 5 stars.
- A rating is optional.
- A person can change their own rating at any time, but never the other person's rating.
- The history shows both ratings separately, with no average.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can remove a history entry that was recorded by mistake. The ratings and notes for that entry are removed with it.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- The history shows the most recent meals first.
- The history keeps everything, with no time limit.

## Acceptance criteria
### Happy path
- Given a planned meal, when either person marks it as cooked, then it appears in the shared history, and both people see it.
- Given a recipe that exists in the recipe book but was not on the menu, when a person records it as cooked on a past date, then it appears in the history.
- Given a meal in the history, when a person gives a rating from 1 to 5 stars, then the history shows that rating for that person, separately from the other person's rating.
- Given both people have rated the same meal, when either views the history, then both ratings are shown separately and no average is shown.
- Given a person has rated a meal, when they change their own rating, then the history shows the new rating.
- Given a cooked meal, when a person adds a note of up to 200 characters, then the note is saved for that person on that meal.
- Given several cooked meals, when either person opens the history, then the most recent meals appear first.
- Given a history entry recorded by mistake, when either person removes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a future date, when a person tries to record a meal as cooked on that date, then the meal is not recorded, because only today or past dates are allowed.

### Edge cases
- Given a cooked meal that nobody has rated, when the history is shown, then the meal appears without ratings, because rating is optional.
- Given a history entry whose recipe was later deleted from the recipe book, when either person views the history, then the entry is still shown with the recipe name it had.
- Given entries recorded a long time ago, when either person views the history, then they are still present, because the history has no time limit.

## Out of scope
- Using ratings to suggest future meals (belongs to sibling story #53).
- Whether the same recipe can be recorded as cooked several times, even on the same day, and whether each time has its own rating and note per person.
- Changing the date of a meal that has already been recorded.
- What the person sees when they try to record a meal for a recipe that does not exist in the recipe book, or write a note longer than 200 characters.
- What the person sees when they try to change the other person's rating or note.
- Whether one entry or two is created when both people mark the same planned meal as cooked at the same time, or one marks it after the other already recorded it.
- What happens to a rating, and what the second person sees, when one person removes an entry while the other is rating it.

## Open questions
- Can each person edit or delete their own note once written, and remove their own rating to go back to "unrated"?

## Confirmed decisions
- The meal history is shared by the whole household; both people see the same history.
- Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history.
- Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A rating is optional, and a person can change their own rating at any time but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it.
- Success is: the household can easily remember what they cooked recently and which meals they both liked.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- Using ratings to suggest future meals belongs to sibling story #53 and is out of scope here.
- The history shows the most recent meals first and keeps everything, with no time limit.
- A meal cannot be recorded as cooked on a future date; only meals cooked today or on a past date are recorded.
