# Keep a history of cooked meals and rate them

**Work item:** #52
**Status:** Needs refinement

## User story
As a member of a household, I want to keep a shared history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals both of us liked.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu (recipes assigned to days of the week, for lunch and dinner) and get a shopping list from it. The app is mostly used on a phone, often in the kitchen. Today there is no record of which meals were actually cooked or of how much each person liked them. The feature is successful if the household can easily remember what it cooked recently and which meals both people liked.

## Business rules
- The meal history is shared by the whole household. Both people see the same history.
- Either person can mark a planned meal as cooked. Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date.
- The history shows the most recent meals first. It keeps everything, with no time limit.
- Each person gives their own rating from 1 to 5 stars. The rating is optional.
- A person can change their own rating at any time, but never the other person's rating.
- The history shows both ratings separately, with no average.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can remove a history entry that was recorded by mistake. Its ratings and notes are removed with it.
- If a recipe is later deleted from the recipe book, its past entries stay in the history with the recipe name they had.

## Acceptance criteria
### Happy path
- Given a meal planned on the weekly menu, when either person marks it as cooked, then it appears in the shared history and both people see it.
- Given a recipe that exists in the recipe book and was not on the menu, when a person records it as cooked on a past date, then it appears in the shared history.
- Given a cooked meal in the history, when a person gives it a rating from 1 to 5 stars, then the history shows that rating as theirs, separate from the other person's rating.
- Given a cooked meal that both people have rated, when either person views the history, then both ratings are shown separately and no average is shown.
- Given a cooked meal, when a person adds a note of up to 200 characters, then the note is saved with that meal.
- Given a cooked meal with a rating from the current person, when they change it, then the new rating replaces the previous one. The other person's rating does not change.
- Given several cooked meals, when a person opens the history, then the most recent meals appear first, with no time limit.
- Given a history entry recorded by mistake, when either person removes it, then the entry disappears from the history together with its ratings and notes.

### Errors
- Given a person trying to record a meal with a future date, when they confirm, then the meal is not recorded and they see a message explaining that only meals already cooked can be recorded.

### Edge cases
- Given a cooked meal with no rating from a person, when the history is shown, then the meal is still shown, and that person's rating is shown as not given.
- Given a history entry whose recipe is later deleted from the recipe book, when a person opens the history, then the entry is still there with the recipe name it had, along with its ratings and notes.
- Given a cooked meal rated by the other person, when the current person looks at it, then they cannot change the other person's rating.

## Out of scope
- What happens to a person's ratings, notes and recorded history entries if that person leaves the household.
- Recording the same recipe more than once on the same day (for example, at lunch and dinner), and marking the same planned meal as cooked twice.
- Correcting the date or recipe of an entry already recorded, as opposed to deleting it and creating it again.
- What happens to a cooked-meal entry, with its ratings and notes, if the weekly menu where it was planned is changed or deleted.
- Whether the history shows the old or the new name when a recipe is renamed in the recipe book.
- What the person sees when they write a note longer than 200 characters.
- What happens when both people mark the same planned meal as cooked at the same time, or when one person removes an entry while the other is rating it.

## Confirmed decisions
- The history is shared by the whole household, and both people see the same one.
- Either person can mark a planned meal as cooked. Only meals marked as cooked appear in the history.
- A meal can be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
- A meal cannot be recorded with a future date. The person sees a message explaining that only meals already cooked can be recorded.
- Each person gives their own optional rating from 1 to 5 stars. They can change it at any time, but never the other person's rating.
- The history shows both ratings separately, with no average.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can remove a history entry recorded by mistake. Its ratings and notes are removed with it.
- If a recipe is deleted from the recipe book, its past entries stay in the history with the recipe name they had.
- The history shows the most recent meals first and keeps everything, with no time limit.
- The goal is that the household can easily remember what it cooked recently and which meals both people liked.
- In scope: marking meals as cooked (planned, or past with existing recipes), a rating of 1 to 5 stars per person, a short note of up to 200 characters, and showing both ratings separately with no average.
- Using ratings to suggest future meals belongs to sibling story #53 and is out of scope here.

## Open questions
- Una vez dada, ¿puede una persona quitar su valoración y volver a «sin valorar»? ¿Puede editar o borrar su propia nota después de escribirla?
