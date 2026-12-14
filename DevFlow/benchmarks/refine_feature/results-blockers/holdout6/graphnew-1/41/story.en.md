# Remind to prepare ahead for a planned meal

**Work item:** #41
**Status:** Ready for technical planning

## User story
As a member of a two-person household, I want to be reminded in the app to do the preparation a planned meal needs ahead of time, so that we no longer discover on the day that we forgot to prepare something for the meal.

## Context and problem
- Two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and obtain a shopping list from it.
- Some recipes need something done in advance, for example "dejar las lentejas en remojo" or "descongelar el pollo".
- Today nothing reminds them of these steps, so they can find out on the day of the meal that they forgot to prepare something.
- This story belongs to epic #33, "Shared household meal planning and shopping".

## Business rules
- A preparation step in a recipe is a short text plus the number of hours before the meal by which it must be done.
- The advance time must be between 1 and 72 hours.
- Either person in the household can add, edit or remove preparation steps in a recipe.
- When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time.
- Either person can mark a reminder as done. Once marked, it disappears for both people.
- Reminders are sent only as notifications inside the app.
- If the meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly.

## Acceptance criteria
### Happy path
- Given a recipe, when either person adds a preparation step with a short text and an advance time between 1 and 72 hours, then the step is saved in the recipe.
- Given a recipe with a preparation step, when either person edits or removes that step, then the change is saved in the recipe.
- Given a recipe with a preparation step, when it is planned in the menu, then both people receive an in-app notification with the reminder at the calculated time.
- Given a pending reminder, when either person marks it as done, then it disappears for both people.

### Errors
- Given a preparation step being saved, when the advance time is below 1 or above 72 hours, then an error message is shown and the step is not saved.

### Edge cases
- Given a meal is planned when the reminder time has already passed, when it is added to the menu, then the reminder is sent immediately and says it is late.
- Given a meal with pending reminders, when it is removed from the menu, then its pending reminders are cancelled.
- Given a meal with pending reminders, when it is moved to another day, then its pending reminders are moved accordingly.

## Out of scope
- Defining at what time each menu meal (for example lunch and dinner) is considered to take place to calculate the reminder time, and any time window (for example at night or early morning) in which reminders must not be sent.
- Defining what happens to the pending reminders of an already planned meal when its recipe's preparation step is changed (other text or other advance hours) or removed.
- Email or SMS reminders.
- Reminders for buying ingredients, which are handled by the shopping list stories #39 and #40.

## Confirmed decisions
- A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done.
- The advance time must be between 1 and 72 hours. Any other value shows an error message and the step is not saved.
- Either person in the household can add, edit or remove preparation steps in a recipe.
- When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time.
- Either person can mark a reminder as done, and then it disappears for both.
- Reminders are sent only as notifications inside the app. Email or SMS reminders are out of scope.
- Reminders for buying ingredients are not part of this story. Buying is handled by the shopping list stories #39 and #40.
- If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
- If the meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly.
- Success is: the two people no longer discover on the day that they forgot to prepare something for the meal.
