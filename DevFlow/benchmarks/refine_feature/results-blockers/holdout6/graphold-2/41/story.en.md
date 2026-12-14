# Remind to prepare ahead for a planned meal

**Work item:** #41
**Status:** Ready for technical planning

## User story
As a member of a two-person household, I want to be reminded in the app to prepare something ahead for a planned meal, so that we don't forget the advance preparation and can cook the planned meal on the day it is scheduled.

## Context and problem
Two people (the owner and their partner) share one household, speak Spanish and mostly use the app on a phone. They keep recipes, plan the week's menu and get a shopping list from it. Some recipes need something done in advance, for example "dejar las lentejas en remojo" or "descongelar el pollo". Without a reminder, they can discover on the day of the meal that they forgot the preparation. This story is part of epic #33, "Shared household meal planning and shopping".

Success means the two people no longer discover on the day that they forgot to prepare something for the meal.

## Business rules
- A preparation step is written in a recipe as a short text plus how many hours before the meal it must be done.
- The advance time must be between 1 and 72 hours.
- Either person in the household can add, edit or remove preparation steps in a recipe.
- When a recipe with a preparation step is planned in the menu, both people in the household receive the reminder at the calculated time (meal time minus the advance hours).
- Reminders are sent only as notifications inside the app.
- Either person can mark a reminder as done. Once marked, it disappears for both people.
- If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
- If a meal is removed from the menu, its pending reminders are cancelled.
- If a meal is moved to another day, its pending reminders are moved accordingly.

## Acceptance criteria
### Happy path
- Given a recipe, when either person adds a preparation step with a short text and an advance time between 1 and 72 hours, then the step is saved in the recipe.
- Given a recipe with a preparation step, when either person edits or removes that step, then the change is saved.
- Given a recipe with a preparation step, when it is planned in the menu and the reminder time is still in the future, then both people receive the reminder inside the app at the calculated time.
- Given a pending reminder, when either person marks it as done, then it disappears for both people.

### Errors
- Given a person is adding or editing a preparation step, when the advance time is below 1 or above 72 hours, then an error message is shown and the step is not saved.

### Edge cases
- Given a recipe with a preparation step, when it is planned in the menu and the reminder time has already passed, then both people receive the reminder immediately and it says it is late.
- Given a meal with pending reminders, when the meal is removed from the menu, then its pending reminders are cancelled.
- Given a meal with pending reminders, when the meal is moved to another day, then its pending reminders are moved accordingly.

## Out of scope
- What happens to pending reminders of a planned meal when someone edits a preparation step (text or advance time) of its recipe: whether they are updated, cancelled or kept as they were.
- What happens to pending reminders of planned meals when someone deletes a preparation step or the whole recipe: whether they are cancelled or kept.
- What happens to reminders already sent or already marked as done when the step is edited or deleted, or the recipe is deleted: whether they stay as they were or also change.

## Confirmed decisions
- Both people in the household receive the reminder of what needs to be prepared.
- Either person in the household can add, edit or remove preparation steps in a recipe. When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. Either person can mark a reminder as done, and then it disappears for both.
- A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. The advance time must be between 1 and 72 hours; any other value shows an error message and the step is not saved. If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
- The main benefit is that they don't forget the advance preparation and can cook the planned meal on the day it is scheduled.
- Success is: the two people no longer discover on the day that they forgot to prepare something for the meal.
- Either person can mark a reminder as done, and then it disappears for both.
- Reminders are sent only as notifications inside the app; email or SMS reminders are out of scope.
- Reminders for buying ingredients are not part of this story; buying is handled by the shopping list stories #39 and #40.
- If the meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly.
