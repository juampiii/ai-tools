# Remind to prepare ahead for a planned meal

**Work item:** #41
**Status:** Needs refinement

## User story
As a member of a two-person household, I want to be reminded in the app to do the preparation a planned meal needs ahead of time, so that we no longer discover on the day that we forgot to prepare something for the meal.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. The app is mostly used on a phone. Some recipes need something done in advance, for example "dejar las lentejas en remojo" or "descongelar el pollo". Today nothing reminds them, so they can find out on the day of the meal that they forgot the preparation. This story belongs to epic #33, "Shared household meal planning and shopping".

## Business rules
- A recipe can have a preparation step. The step is a short text plus how many hours before the meal it must be done.
- The advance time must be between 1 and 72 hours.
- Only meals in the weekly menu whose recipe has a preparation step get a reminder.
- When a recipe with a preparation step is planned in the menu, both people in the household receive the reminder at the calculated time.
- If the same recipe is planned in several meals, each planned meal gets its own reminder. Each one is calculated from the time of that meal.
- If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
- Reminders are sent only as notifications inside the app.
- Either person can mark a reminder as done. It then disappears for both.
- If a meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly.

## Acceptance criteria
### Happy path
- Given a recipe with the preparation step "dejar las lentejas en remojo" set to 12 hours before the meal, when either person plans that recipe in the weekly menu with enough time left, then both people receive an in-app notification with that step at the calculated time.
- Given a pending reminder, when either person marks it as done, then it disappears for both people.
- Given a recipe with a preparation step planned in two different meals of the week, when both are planned, then each meal has its own independent reminder, calculated from the time of that meal.
- Given a planned meal with a pending reminder, when the meal is removed from the menu, then its pending reminders are cancelled.
- Given a planned meal with a pending reminder, when the meal is moved to another day, then its pending reminders are moved accordingly.

### Errors
- Given a person editing a recipe's preparation step, when they enter an advance time outside the 1 to 72 hour range, then an error message is shown and the step is not saved.

### Edge cases
- Given a recipe with a preparation step, when it is planned with less time before the meal than the advance time requires, then both people receive the reminder immediately and it says it is late.
- Given a recipe without a preparation step, when it is planned in the menu, then no reminder is created.

## Out of scope
- Whether a reminder that falls in the early morning or at night is sent at that exact time or moved to a reasonable hour, and what that hour would be.
- What happens to pending and already sent reminders when a recipe or its preparation step is deleted.
- What happens to a pending reminder when, after the meal is planned, the recipe is replaced by another one or the preparation step (text or advance hours) is edited: whether it is cancelled, recalculated or kept as it was.
- The time of day at which each meal of the menu (for example comida and cena) is considered to happen, for the purpose of calculating when the reminder arrives.

## Confirmed decisions
- Both people in the household receive the preparation reminder, not only the person who planned the meal.
- Each recipe can state the preparation task and how long in advance it must be done.
- A preparation step is written in the recipe as a short text plus how many hours before the meal it must be done. When a recipe with a preparation step is planned in the menu, both people receive the reminder at the calculated time. The advance time must be between 1 and 72 hours. Any other value shows an error message and the step is not saved. If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
- Reminders are sent only as notifications inside the app. Email or SMS reminders are out of scope.
- Success is that the two people no longer discover on the day that they forgot to prepare something for the meal.
- Only meals in the weekly menu whose recipe states a preparation step are in scope.
- Either person can mark a reminder as done, and then it disappears for both.
- If a meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly.
- If a meal is planned with less time than needed, the reminder is sent immediately and says it is late.
- Reminders to buy ingredients are not part of this story. Shopping is handled in the shopping list stories #39 and #40.
- A separate reminder is sent for each planned meal, calculated from the time of that meal.

## Open questions
- The exclusion about the time of day of each meal makes the story ambiguous. Reminders are calculated as "N hours before the meal", but the menu only gives the day and the meal type. Should this be deliberately left to planning, or should each meal type (for example comida, cena) get a specific time? Without this, the reminder time cannot be defined.
