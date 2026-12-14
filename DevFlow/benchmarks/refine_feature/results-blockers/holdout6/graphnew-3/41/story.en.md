# Remind to prepare ahead for a planned meal

**Work item:** #41
**Status:** Ready for technical planning

## User story
As a member of a two-person household that shares a meal plan, I want to be reminded in the app to do a preparation step ahead of a planned meal, so that we no longer discover on the day that we forgot to prepare something for the meal.

## Context and problem
The household (the owner and their partner) shares recipes, plans the week's menu and gets a shopping list from it. The app is mostly used on a phone. Some recipes need something done in advance, for example soaking lentils ("dejar las lentejas en remojo") or defrosting chicken ("descongelar el pollo"). Nothing reminds them of these steps, so they can find out on the day of the meal that they forgot one. This story is part of epic #33, "Shared household meal planning and shopping".

## Business rules
- A preparation step is written in the recipe as a short text plus the number of hours before the meal it must be done.
- The advance time must be between 1 and 72 hours.
- A recipe can have at most three preparation steps.
- Only recipes that have at least one preparation step generate reminders when they are planned in the menu.
- Both household members (the owner and their partner) receive the reminder.
- Reminders are sent only as notifications inside the app.
- If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
- If a planned meal is removed from the menu, its pending reminders are cancelled.
- If a planned meal is moved to another day or time, its pending reminders are rescheduled relative to the new date and time.

## Acceptance criteria
### Happy path
- Given a recipe with a preparation step (a short text and an advance time between 1 and 72 hours), when the recipe is planned as a meal in the menu, then a reminder is scheduled for that many hours before the meal.
- Given a scheduled reminder, when its time arrives, then both household members receive a notification inside the app with the preparation step.
- Given a recipe with no preparation step, when it is planned in the menu, then no reminder is scheduled.
- Given a recipe with up to three preparation steps, when it is saved, then all of its steps are stored.
- Given a planned meal with pending reminders, when the meal is removed from the menu, then its pending reminders are cancelled.
- Given a planned meal with pending reminders, when the meal is moved to another day or time, then its pending reminders are rescheduled relative to the new date and time.

### Errors
- Given a preparation step whose advance time is below 1 or above 72 hours, when the user tries to save it, then an error message is shown and the step is not saved.

### Edge cases
- Given a recipe with a preparation step whose reminder time has already passed, when the recipe is planned in the menu, then the reminder is sent immediately to both household members and says it is late.

## Out of scope
- What happens to an already scheduled reminder when the recipe's preparation step (its text or advance time) is modified or deleted before the reminder is sent.
- Notifying the two people that a preparation is no longer needed or has changed, when the meal is changed or removed from the menu after the reminder was sent.
- Email or SMS reminders.
- Reminders to buy ingredients, which are handled by the shopping list stories #39 and #40.

## Confirmed decisions
- Both household members (the owner and their partner) receive the preparation reminder.
- A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done.
- Only recipes that have a preparation step generate a reminder when they are planned in the menu.
- The advance time must be between 1 and 72 hours. Any other value shows an error message and the step is not saved.
- If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
- Success is that the two people no longer discover on the day that they forgot to prepare something for the meal.
- Reminders are sent only as notifications inside the app. Email or SMS reminders are out of scope.
- Reminders for buying ingredients are not part of this story. Buying is handled by the shopping list stories #39 and #40.
- If the meal is removed from the menu, its pending reminders are cancelled. If it is moved to another day or time, they are rescheduled to the new date and time.
- A recipe can have at most three preparation steps. Each one is written as a short text plus how many hours before the meal it must be done.

## Open questions
These questions do not block the story.
- If a planned meal is added to the menu when fewer hours remain than the advance time of several of its steps, are several late reminders sent at once, or a single grouped one? Also, what happens if the same recipe is planned twice on the same day?
