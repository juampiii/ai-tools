# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a two-person household, I want to keep a history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. A planned menu assigns recipes to days of the week (lunch and dinner). The app is mostly used on a phone, often in the kitchen.

Today there is no record of which meals were actually cooked or how much each person liked them. The household needs a history that makes it easy to remember what they cooked recently and which meals they both liked.

## Business rules
- Both people in the household can record cooked meals and rate them, with the same permissions.
- Either person can mark a planned meal as cooked. Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date.
- Each person gives their own rating from 1 to 5 stars. A rating is optional.
- The history shows both people's ratings separately, with no average.
- A person can change their own rating at any time, but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can remove a history entry that was recorded by mistake. The ratings and notes for that entry are removed with it.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- The history shows the most recent meals first and keeps everything, with no time limit.

## Acceptance criteria
### Happy path
- Given a meal on the planned menu, when either person marks it as cooked, then it appears in the history.
- Given a recipe in the recipe book that was not on the menu, when either person records it as cooked on a past date, then it appears in the history with that date.
- Given a cooked meal in the history, when a person gives it a rating from 1 to 5 stars, then the history shows that person's rating.
- Given a cooked meal rated by both people, when the history is shown, then both ratings appear separately and no average is shown.
- Given a person's existing rating on a cooked meal, when that person changes it, then the history shows the new rating.
- Given a cooked meal, when a person adds a note of up to 200 characters, then the note is saved as that person's note for that meal.
- Given several cooked meals, when the history is shown, then the most recent meals appear first.
- Given a history entry recorded by mistake, when either person removes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a person recording a meal, when they enter a future date, then the meal is not recorded and a message explains that only meals already cooked can be recorded.
- Given a person writing a note, when the note is longer than 200 characters, then the note is not saved beyond the 200-character limit.
- Given a cooked meal rated by the other person, when a person tries to change that rating, then the change is not allowed.

### Edge cases
- Given a meal that was cooked but not rated, when the history is shown, then the entry appears without a rating.
- Given a cooked meal with one person's rating, when the history is shown, then only that person's rating appears and the other person's rating is shown as not given.
- Given a recipe with past entries in the history, when the recipe is deleted from the recipe book, then those entries stay in the history with the recipe name they had.
- Given a meal cooked long ago, when the history is shown, then the entry is still there, because the history has no time limit.

## Out of scope
- Filtering or searching the history.
- Showing an average rating per recipe.
- Using the history or ratings to suggest meals (belongs to sibling story #53).
- Deciding whether the same recipe can be recorded more than once on the same day and in the same meal (lunch or dinner).
- Deciding whether a meal not on the menu must say if it was lunch or dinner, or whether the date is enough.
- Deciding which date is saved when a menu meal is cooked on a different day than planned (the planned date or the day it was actually cooked).
- Deciding what happens when both people try to record the same meal at the same time.

## Confirmed decisions
- Both people in the household can record cooked meals and rate them, with the same permissions.
- Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date. The user sees a message explaining that only meals already cooked can be recorded.
- Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average.
- A rating is optional. A person can change their own rating at any time but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- Success is: the household can easily remember what they cooked recently and which meals they both liked.
- Using ratings to suggest future meals belongs to sibling story #53 and is out of scope here.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it.
- The history shows the most recent meals first and keeps everything, with no time limit.

## Open questions
- ¿Puede cada persona editar o borrar su propia nota después de guardarla, y puede quitar su valoración una vez dada (volver a «sin valorar»), o solo cambiarla por otra de 1 a 5 estrellas?
