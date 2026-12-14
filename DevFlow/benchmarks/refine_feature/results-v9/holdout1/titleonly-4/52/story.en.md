# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a household, I want to keep a shared history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals both of us liked.

## Context and problem
Work item #52 has only a title and no description. The household needs to be able to easily remember what it cooked recently and which meals both people liked. The history is shared by the whole household, and both people see the same history. Only meals marked as cooked appear in it.

## Business rules
- The history is shared by the whole household, and both people see the same history.
- Either person can mark a planned meal as cooked.
- Only meals marked as cooked appear in the history. A planned meal that is not marked as cooked does not appear.
- A cooked meal can be registered on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be registered with a future date.
- Each person gives their own rating from 1 to 5 stars.
- The rating is optional.
- Each person can change their own rating at any time, but never the other person's rating.
- The history shows both ratings separately, with no average.
- Each person can add at most one short note per cooked meal, up to 200 characters.
- Either person can delete a history entry that was registered by mistake. Its ratings and notes are deleted with it.
- The history shows the most recent meals first.
- The history keeps everything, with no time limit.
- If a recipe is deleted from the recipe book later, its past entries stay in the history with the name the recipe had.

## Acceptance criteria
### Happy path
- Given a planned meal, when either person marks it as cooked, then it appears in the shared history, and both people see it.
- Given a recipe that exists in the recipe book and a past date, when a person registers it as cooked even though it was not on the menu, then the entry appears in the history.
- Given a cooked meal in the history, when a person gives a rating from 1 to 5 stars, then the history shows that person's rating separately from the other person's rating, with no average.
- Given a cooked meal that a person has rated, when that person changes their own rating, then the history shows the new rating and the other person's rating does not change.
- Given a cooked meal without a note from a person, when that person adds a note of up to 200 characters, then the note appears on that entry.
- Given several cooked meals, when a person opens the history, then the most recent meals appear first.
- Given a history entry registered by mistake, when either person deletes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a person registering a cooked meal, when they enter a future date, then they see a message explaining that only meals that have already been cooked can be registered, and the entry is not created.

### Edge cases
- Given a planned meal that is never marked as cooked, when a person opens the history, then that meal does not appear.
- Given a recipe with past entries in the history, when the recipe is deleted from the recipe book, then those entries stay in the history with the name the recipe had.
- Given a cooked meal rated by one person, when the other person tries to change that rating, then they cannot, because each person can only change their own rating.

## Out of scope
- Using the ratings to suggest future meals (covered by sibling story #53).
- Whether the same recipe can be registered more than once on the same day or on different dates.
- What happens to a person's ratings and notes if that person leaves the household, and who keeps access to the history.
- Which recipe name the history shows on past entries if a recipe is renamed or modified in the recipe book.
- The messages shown when a person tries to register a meal with a recipe that does not exist, write a note longer than 200 characters, set a rating outside 1 to 5, or act on an entry that the other person has already marked or deleted.
- What happens if both people mark the same planned meal as cooked at the same time, and what the household sees if the history is empty or if one or both people have not yet rated or annotated a meal.

## Confirmed decisions
- The history is shared by the whole household, and both people see the same history.
- Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history.
- A cooked meal can be registered on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be registered with a future date. The user sees a message explaining that only meals that have already been cooked can be registered.
- Each person gives their own rating from 1 to 5 stars. The history shows both ratings separately, with no average.
- The rating is optional. Each person can change their own rating at any time, but never the other person's rating.
- Each person can add a short note per cooked meal, up to 200 characters, with at most one note per person per cooked meal.
- Either person can delete a history entry registered by mistake, and its ratings and notes are deleted with it.
- The history shows the most recent meals first and keeps everything, with no time limit.
- If a recipe is deleted from the recipe book later, its past entries stay in the history with the name the recipe had.
- A planned meal that is not marked as cooked does not appear in the history.
- The benefit sought is that the household can easily remember what it cooked recently and which meals both people liked. The goal is met if the household can do that.
- In scope for this first version: short notes per person and per cooked meal (up to 200 characters). Out of scope: using the ratings to suggest future meals, which belongs to sibling story #53.

## Open questions
- When registering a cooked meal on a past date, is there a limit on how old the date can be, or can it be any date before today?
- Once a meal is marked as cooked, can the marking be undone without deleting the entry? Can its date or recipe be changed afterwards, or can the entry only be deleted and registered again?
- After writing a note, can the person edit or delete it? After giving a rating, can the person remove it and leave the meal unrated, or can they only change it to another rating from 1 to 5 stars?
