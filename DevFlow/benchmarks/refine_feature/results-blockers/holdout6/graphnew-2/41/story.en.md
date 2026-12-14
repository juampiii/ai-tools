# Remind to prepare ahead for a planned meal

**Work item:** #41
**Status:** Needs refinement

## User story
As a member of a two-person household, I want to be reminded to do the preparation a recipe needs in advance when that recipe is planned in the weekly menu, so that we no longer discover on the day that we forgot to prepare something for the meal.

## Context and problem
Two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone. Some recipes need something done in advance, for example leaving lentils to soak or thawing the chicken. Today nothing reminds them, so they can find out on the day that they forgot to prepare something.

## Business rules
- A preparation step is written in the recipe as a short text plus the number of hours before the meal by which it must be done.
- The advance time must be between 1 and 72 hours. Any other value shows an error message and the step is not saved.
- A recipe can have several preparation steps, up to a maximum of three.
- Either person in the household can add, edit or remove preparation steps in a recipe.
- When a recipe with preparation steps is planned in the menu, each step generates its own reminder for both people at the calculated time.
- If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
- Either person can mark a reminder as done. It then disappears for both.
- Reminders are sent only as notifications inside the app.
- If the meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly.

## Acceptance criteria
### Happy path
- Given a recipe, when either person adds a preparation step with a short text and an advance time between 1 and 72 hours, then the step is saved in the recipe.
- Given a recipe with a preparation step, when either person edits or removes that step, then the recipe shows the change.
- Given a recipe with a preparation step, when it is planned in the menu, then both people receive an in-app notification with the reminder at the calculated time.
- Given a pending reminder, when either person marks it as done, then it disappears for both people.

### Errors
- Given a preparation step being saved, when the advance time is less than 1 or more than 72 hours, then an error message is shown and the step is not saved.
- Given a recipe that already has three preparation steps, when someone tries to add a fourth, then it is not added.

### Edge cases
- Given a recipe with a preparation step, when it is planned and the reminder time has already passed, then the reminder is sent immediately to both people and says it is late.
- Given a recipe with several preparation steps (up to three), when it is planned in the menu, then each step generates its own reminder for both people at its own calculated time.
- Given a meal with pending reminders, when the meal is removed from the menu, then its pending reminders are cancelled.
- Given a meal with pending reminders, when the meal is moved to another day, then its pending reminders are moved accordingly.

## Out of scope
- Deciding the time of day of each planned meal (for example fixed times for lunch and dinner, or a time chosen when planning), which is needed to calculate when each reminder arrives and whether it is late.
- Defining what happens to an already created reminder when its preparation step is edited (text or advance time) or removed from the recipe.
- Email or SMS reminders.
- Reminders for buying ingredients (buying is handled by the shopping list stories #39 and #40).

## Open questions
- The time of day of each planned meal was set out of scope, but without it the reminder time ("X hours before the meal") and the "late" check cannot be calculated. This makes the core of the story meaningless as it stands. How is the meal time defined, for example fixed times for lunch and dinner, or a time chosen when planning?
- If a recipe that has preparation steps and is planned in the menu is deleted, what happens to its pending reminders? (Non-blocking.)
- If the same recipe is planned in several meals of the week, does each meal generate its own reminders? And what happens if two steps of a recipe fall at the same time? (Non-blocking.)

## Confirmed decisions
- When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time.
- Either person can mark a reminder as done, and then it disappears for both.
- A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done.
- Either person in the household can add, edit or remove preparation steps in a recipe.
- Success is: the two people no longer discover on the day that they forgot to prepare something for the meal.
- The advance time must be between 1 and 72 hours. Any other value shows an error message and the step is not saved.
- If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
- Reminders are sent only as notifications inside the app.
- Out of scope: email or SMS reminders, and reminders for buying ingredients (buying is handled by the shopping list stories #39 and #40).
- A recipe can have several preparation steps, up to a maximum of three. Each step is written as a short text plus the hours of advance relative to the meal, and generates its own reminder for both people at the calculated time.
- If the meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly.
