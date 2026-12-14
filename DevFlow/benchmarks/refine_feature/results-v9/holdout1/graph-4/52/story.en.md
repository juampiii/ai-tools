# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a two-person household, I want to keep a history of the meals we cooked and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes in a shared recipe book, plan the week's menu (recipes assigned to days of the week, for lunch and dinner) and get a shopping list from it. The app is mostly used on a phone, often in the kitchen. Today there is no record of the meals the household has actually cooked or of how much each person liked them. This story adds that history and the ratings.

## Business rules
- Both people in the household have the same permissions. Each can view the history, register cooked meals and rate them.
- Either person can mark a planned meal (a lunch or dinner of a given day) as cooked.
- Only meals marked as cooked appear in the history.
- A meal can also be registered as cooked on a past date even if it was not in the menu, as long as the recipe exists in the shared recipe book.
- A meal cannot be registered with a future date.
- Each person gives their own rating from 1 to 5 stars.
- The history shows both ratings separately, with no average.
- Rating is optional.
- Each person can change their own rating at any time, but never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can delete a history entry that was registered by mistake. Deleting an entry also deletes its ratings and notes.
- If a recipe is later deleted from the shared recipe book, its past entries stay in the history with the recipe name they had.
- The history shows the most recent meals first.
- The history keeps everything, with no time limit.

## Acceptance criteria
### Happy path
- Given a meal is planned in the weekly menu, when either person marks it as cooked, then it appears in the history.
- Given a recipe exists in the shared recipe book and a past date, when either person registers it as cooked on that date even though it was not in the menu, then it appears in the history.
- Given a cooked meal is in the history, when a person gives it a rating from 1 to 5 stars, then the history shows that person's rating for the meal.
- Given both people have rated the same cooked meal, when either of them views the history, then both ratings are shown separately and no average is shown.
- Given a cooked meal is in the history, when a person adds a note of up to 200 characters, then the note is saved with that meal.
- Given a person has already rated a meal, when they change their own rating, then the history shows the new rating.
- Given several meals are in the history, when a person opens it, then the most recent meals are shown first.
- Given a planned meal has not been marked as cooked, when a person views the history, then that meal does not appear.

### Errors
- Given a person tries to register a meal with a future date, when they confirm, then the meal is not registered and a message explains that only meals that have already been cooked can be registered.

### Edge cases
- Given a cooked meal has not been rated, when the history is shown, then the meal appears without a rating, because rating is optional.
- Given a recipe was deleted from the shared recipe book after being cooked, when a person views the history, then its past entries are still shown with the recipe name they had.
- Given an entry was registered by mistake, when either person deletes it, then the entry and its ratings and notes are removed from the history.
- Given the other person has rated a meal, when a person tries to change that rating, then they cannot, and only their own rating can be changed.

## Out of scope
- Using the ratings to suggest future meals, which belongs to sibling story #53.
- Whether the same recipe can be registered more than once on the same day and for the same meal (lunch or dinner), and whether lunch or dinner must be indicated when registering a past meal that was not in the menu.
- What happens when both people mark the same planned meal as cooked (one entry or two), and what happens if one person deletes an entry while the other is rating it.
- What happens to a person's ratings, notes and access to the history if they leave the household or their account is deleted.
- Whether the history shows the new name or the original name when a recipe is renamed or modified without being deleted.
- Whether marking a meal as cooked changes the planned weekly menu or the shopping list.
- What the person sees if a note exceeds 200 characters, if the chosen recipe no longer exists in the recipe book, or if the cooked meal or the rating cannot be saved.

## Confirmed decisions
- Who can view the history and rate meals: both people in the household can view the history, register cooked meals and rate them, with the same permissions.
- How a meal reaches the history: either person can mark a planned meal as cooked, and only meals marked as cooked appear in the history. A meal can also be registered as cooked on a past date even if it was not in the menu, as long as the recipe exists in the shared recipe book. A meal cannot be registered with a future date. The user sees a message explaining that only meals that have already been cooked can be registered.
- Benefit sought: the household can easily remember what it cooked recently and which meals both people liked.
- How meals are rated: each person gives their own rating from 1 to 5 stars, and the history shows both ratings separately, with no average. Rating is optional, and each person can change their own rating at any time, but never the other person's. Each person can add one short note per cooked meal, up to 200 characters.
- How success is judged: the household can easily remember what it cooked recently and which meals both people liked.
- Scope: each person can add one short note per cooked meal, up to 200 characters. Using the ratings to suggest future meals is out of scope and belongs to sibling story #53.
- Changing or deleting entries, retention and recipe deletion: rating is optional, and each person can change their own rating at any time, but never the other person's. Either person can delete a history entry registered by mistake, and its ratings and notes are deleted with it. If a recipe is later deleted from the shared recipe book, its past entries stay in the history with the recipe name they had. The history shows the most recent meals first and keeps everything, with no time limit.
- Editing own notes and ratings: rating is optional, and each person can change their own rating at any time, but never the other person's. Each person can add one short note per cooked meal, up to 200 characters.
- Search, filters and ordering: the history shows the most recent meals first and keeps everything, with no time limit.

## Open questions
- Are meal photos and searching or filtering the history by rating, date or recipe out of scope for this story, so that a list ordered from most recent to oldest is enough?
