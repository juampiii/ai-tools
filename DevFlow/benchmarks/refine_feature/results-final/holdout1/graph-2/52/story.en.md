# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Ready for technical planning

## User story
As a member of a two-person household (the owner or their partner), I want to keep a history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem
The household (the owner and their partner) shares recipes, plans the week's menu (recipes assigned to days, lunch and dinner) and obtains a shopping list from it. The app is mostly used on a phone, often in the kitchen. This is part of epic #33, "Shared household meal planning and shopping". There is currently no record of which meals were actually cooked or how much each person liked them. Success is that the household can easily remember what they cooked recently and which meals they both liked.

## Business rules
- Both people in the household can record cooked meals and rate them.
- Either person can mark a planned meal from the weekly menu as cooked. Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date. The user sees a message explaining that only meals already cooked can be recorded.
- Each person gives their own rating from 1 to 5 stars. The history shows both ratings separately, with no average.
- A rating is optional.
- A person can change their own rating at any time, but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- The history shows the most recent meals first and keeps everything, with no time limit.
- Either person can remove a history entry that was recorded by mistake. The ratings and notes for that entry are removed with it.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.

## Acceptance criteria
### Happy path
- Given a meal planned on the weekly menu, when either person marks it as cooked, then it appears in the history.
- Given a recipe that exists in the recipe book and a past date, when either person records it as cooked although it was not on the menu, then it appears in the history.
- Given a meal in the history, when a person gives it a rating from 1 to 5 stars, then the history shows that person's rating.
- Given a meal in the history that both people have rated, when either person views the history, then both ratings are shown separately and no average is shown.
- Given a meal in the history, when a person adds a note of up to 200 characters, then the note is saved as that person's note for that meal.
- Given a person's own rating on a meal, when they change it to another value from 1 to 5, then the history shows the new rating.
- Given several cooked meals, when a person opens the history, then the most recent meals appear first and older meals are still there.
- Given an entry recorded by mistake, when either person removes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a person records a meal with a future date, when they try to save it, then the meal is not recorded and they see a message explaining that only meals already cooked can be recorded.
- Given a person views a meal in the history, when they try to change the other person's rating, then they cannot.

### Edge cases
- Given a cooked meal with no ratings, when a person views the history, then the meal still appears, because a rating is optional.
- Given a recipe that is deleted from the recipe book after being cooked, when a person views the history, then its past entries remain with the recipe name they had.
- Given a planned meal that has not been marked as cooked, when a person views the history, then it does not appear.

## Out of scope
- Using ratings to suggest future meals (belongs to sibling story #53).
- What happens to the history, ratings and notes if one of the two people leaves the household.
- Recording the same recipe more than once on the same day, and indicating whether it was lunch or dinner.
- Changing the date of a meal already in the history, and who could do it (the story does not define whether it is possible or whether the entry must be removed and recorded again).
- What should happen when a person tries to mark as cooked a menu meal that the other person already marked as cooked.
- The exact messages shown when a note exceeds 200 characters, when the recipe no longer exists at the time of recording, or when the record cannot be saved.
- Whether marking a meal as cooked or removing it from the history changes anything in the planned weekly menu or the shopping list.
- Whether each person can edit or delete their own note after writing it.

## Confirmed decisions
- Both people in the household can record cooked meals and rate them.
- Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date; the user sees a message explaining that only meals already cooked can be recorded.
- Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average.
- A rating is optional, and a person can change their own rating at any time but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- Success is: the household can easily remember what they cooked recently and which meals they both liked.
- Using ratings to suggest future meals belongs to sibling story #53 and is out of scope here.
- The history shows the most recent meals first and keeps everything, with no time limit.
- Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
