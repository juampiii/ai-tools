# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Needs refinement

## User story
As a person in a shared household, I want to record the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu (recipes assigned to days of the week, for lunch and dinner) and obtain a shopping list from it. The app is mostly used on a phone, often in the kitchen. Today there is no record of which meals were actually cooked or how much each person liked them.

## Business rules
- Both people in the household can record cooked meals and rate them, with the same permissions.
- Either person can mark a planned meal from the weekly menu as cooked.
- Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as its recipe exists in the recipe book.
- A meal cannot be recorded with a future date.
- Each person gives their own rating from 1 to 5 stars.
- A rating is optional.
- A person can change their own rating at any time, but never the other person's rating.
- The history shows both ratings separately, with no average.
- Each person can add one short note per cooked meal, up to 200 characters.
- The history shows the most recent meals first and keeps everything, with no time limit.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- Either person can remove a history entry that was recorded by mistake. The ratings and notes for that entry are removed with it.

## Acceptance criteria
### Happy path
- Given a meal is planned on the weekly menu, when either person marks it as cooked, then it appears in the history.
- Given a recipe that exists in the recipe book was cooked on a past date but was not on the menu, when either person records it as cooked on that date, then it appears in the history.
- Given a cooked meal in the history, when a person gives it a rating from 1 to 5 stars, then the history shows that person's rating for the meal.
- Given both people have rated the same cooked meal, when either opens the history, then both ratings are shown separately and no average is shown.
- Given a cooked meal in the history, when a person adds a note of up to 200 characters, then the note is saved with that meal.
- Given a person has already rated a meal, when they change their own rating, then the new rating replaces the previous one.
- Given several meals in the history, when a person opens it, then the most recent meals are shown first.
- Given a meal in the history that has no ratings, when a person opens the history, then the meal appears without ratings.
- Given an entry recorded by mistake, when either person removes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a person tries to record a meal with a future date, when they submit it, then the meal is not recorded and a message explains that only meals already cooked can be recorded.

### Edge cases
- Given a recipe was cooked and later deleted from the recipe book, when a person opens the history, then the past entries are still shown with the recipe name they had.
- Given a meal was never marked as cooked, when a person opens the history, then that meal does not appear.
- Given a note of more than 200 characters, when a person tries to save it, then the note is not accepted as written.

## Out of scope
- Deciding whether the history shows the recipe data as it was when cooked or the current data, if a recipe is modified (for example, renamed) after being cooked.
- Deciding what happens to a history entry if its meal is changed or removed from the weekly menu after being marked as cooked.
- Deciding whether the same recipe can be recorded more than once on the same day, and whether one entry or two should remain if both people mark the same menu meal as cooked at the same time.
- Deciding whether a rating already given can be removed to leave the meal unrated, or can only be replaced by another rating from 1 to 5 stars.
- Deciding whether a person can modify or delete a note after writing it, and whether this applies only to their own note or also to the other person's note.

## Confirmed decisions
- Both people in the household can record cooked meals and rate them, with the same permissions.
- Either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date. The user sees a message explaining that only meals already cooked can be recorded.
- Each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average.
- A rating is optional. A person can change their own rating at any time but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- The history shows the most recent meals first and keeps everything, with no time limit.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- Either person can remove a history entry that was recorded by mistake, and the ratings and notes for that entry are removed with it.
- Success is: the household can easily remember what they cooked recently and which meals they both liked.

## Open questions
- ¿Qué debe ver la persona cuando intenta registrar una comida con una receta que ya no existe en el recetario, o cuando intenta cambiar la valoración (o la nota) de la otra persona? ¿Y si el guardado falla por otro motivo?
