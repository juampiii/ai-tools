# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a two-person household, I want to keep a history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem
Two people (the owner and their partner) share one household, speak Spanish and keep recipes, plan the week's menu and get a shopping list from it. The app is mostly used on a phone, often in the kitchen. A planned menu assigns recipes to days of the week (lunch and dinner). Today there is no record of what was actually cooked or of how much each person liked it. Success means the household can easily remember what it cooked recently and which meals both people liked.

## Business rules
- Either person in the household can mark a meal as cooked and rate it.
- Any household member can mark a planned meal as cooked.
- Only meals marked as cooked appear in the history.
- A meal that was not on the menu can also be recorded as cooked with a past date, as long as its recipe exists in the recipe book.
- Only today's date or past dates are allowed. A meal with a future date cannot be recorded or marked as cooked.
- Each person gives their own rating from 1 to 5 stars.
- The history shows both ratings separately, with no average.
- A rating is optional.
- Each person can change their own rating at any time, but never the other person's.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can delete a history entry that was recorded by mistake. Its ratings and notes are deleted with it.
- The history shows the most recent meals first, has no time limit and keeps everything.
- If a recipe is deleted from the recipe book later, its past entries stay in the history under the name the recipe had.

## Acceptance criteria
### Happy path
- Given a meal planned for today or a past day, when either person marks it as cooked, then it appears in the history.
- Given a recipe that exists in the recipe book and a past date or today's date, when either person records it as cooked although it was not on the menu, then it appears in the history.
- Given a meal in the history, when a person gives it a rating from 1 to 5 stars, then the history shows that person's rating.
- Given a meal in the history that both people have rated, when either person views the history, then both ratings are shown separately with no average.
- Given a person's own rating on a history entry, when that person changes it, then the history shows the new rating.
- Given a meal in the history, when a person adds a note of up to 200 characters, then the note is shown as that person's note on that entry.
- Given several cooked meals, when a person views the history, then the most recent meals come first and no entries are hidden because of their age.
- Given a history entry recorded by mistake, when either person deletes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a meal with a future date, when a person tries to mark it as cooked or record it, then the meal is not recorded and the person sees a message explaining that only meals that have already been cooked can be recorded.

### Edge cases
- Given a meal cooked today, when a person records it, then it is accepted because today's date is allowed.
- Given a history entry that has not been rated, when a person leaves it unrated, then the entry stays in the history because rating is optional.
- Given a history entry with the other person's rating, when a person tries to change it, then it cannot be changed. Each person can only change their own rating.
- Given a history entry for a recipe that is later deleted from the recipe book, when a person views the history, then the entry is still there under the name the recipe had.

## Out of scope
- Using ratings to suggest future meals (belongs to sibling story #53).
- Any change to the weekly menu or the shopping list when a meal is marked as cooked.
- Showing ratings in the recipe book.
- How an unrated meal or a missing note is displayed in the history.
- Whether the same recipe can be recorded more than once on the same day, and whether the same planned meal can be marked as cooked twice.
- Whether the history shows the new name or the old name when a recipe is modified without being deleted.
- What happens to a person's ratings and notes, and who keeps access to the history, if one of the two people leaves the household.
- What happens to a history entry when the meal is changed or removed from the weekly menu after it was marked as cooked.
- Whether a person can delete their own note or remove a rating they already gave.
- What happens when both people edit or delete the same entry at the same time.

## Confirmed decisions
- Either person in the household can record cooked meals and rate them.
- Any household member can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal with a past date can also be recorded as cooked although it was not on the menu, as long as its recipe exists in the recipe book.
- Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. Rating is optional, and each person can change their own rating at any time but never the other person's. Each person can add a short note of up to 200 characters per cooked meal.
- Success means the household can easily remember what it cooked recently and which meals both people liked. Using ratings to suggest future meals belongs to sibling story #53 and is out of scope.
- In scope: viewing the history (most recent meals first, no time limit, everything kept), optional rating with 1 to 5 stars, changing only one's own rating at any time, and adding a short note of up to 200 characters per person and cooked meal. Out of scope: using ratings to suggest meals (#53).
- A meal cannot be recorded with a future date. Only past dates or today's date are accepted.
- A meal with a future date cannot be marked as cooked. The person sees a message explaining that only meals already cooked can be recorded.
- Either person can delete a history entry recorded by mistake, and its ratings and notes are deleted with it.
- If a recipe is deleted from the recipe book later, its past entries stay in the history under the name the recipe had.
- If a person tries to record a meal with a future date, they see a message explaining that only meals already cooked can be recorded.

## Open questions
- Is there a limit on how far back in the past the date of a recorded meal can be when the meal was not on the menu, or is any past date accepted?
