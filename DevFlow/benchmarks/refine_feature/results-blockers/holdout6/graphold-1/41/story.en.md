# Remind to prepare ahead for a planned meal

**Work item:** #41
**Status:** Needs refinement

## User story
As a member of a two-person household (the owner or their partner), I want to be reminded in the app to do the preparation a planned meal needs ahead of time, so that we no longer discover on the day of the meal that we forgot to prepare something.

## Context and problem
Two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. The app is mostly used on a phone. Some recipes need something done in advance, for example "dejar las lentejas en remojo" or "descongelar el pollo". Today nothing reminds them of these steps, so they can forget them and only notice on the day of the meal.

## Business rules
- A preparation step is written in the recipe as a short text plus the number of hours of lead time before the meal at which it must be done.
- Either person in the household can add, edit or delete preparation steps in a recipe.
- The lead time must be between 1 and 72 hours. Any other value shows an error message and the step is not saved.
- The reminder is sent at the time calculated by subtracting the lead hours from the meal time.
- When a recipe with a preparation step is planned in the menu, both people receive the reminder at that moment.
- Both people in the household receive the reminder for each preparation step.
- Reminders are sent only as in-app notifications.
- Either person can mark a reminder as done, and it then disappears for both.
- If a meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly.

## Acceptance criteria
### Happy path
- Given a recipe, when either person adds a preparation step with a short text and a lead time between 1 and 72 hours, then the step is saved in the recipe.
- Given a recipe with a preparation step, when either person edits or deletes that step, then the recipe shows the change.
- Given a recipe with a preparation step, when a person plans it in the menu, then both people in the household receive the reminder as an in-app notification.
- Given a pending reminder, when either person marks it as done, then it disappears for both people.
- Given a planned meal with pending reminders, when the meal is removed from the menu, then its pending reminders are cancelled.
- Given a planned meal with pending reminders, when the meal is moved to another day, then its pending reminders are moved accordingly.

### Errors
- Given a preparation step being saved, when its lead time is below 1 or above 72 hours, then an error message is shown and the step is not saved.

### Edge cases
- Given a recipe with a preparation step, when it is planned and the reminder time (meal time minus lead hours) has already passed, then the reminder is sent immediately and says it is arriving late.

## Out of scope
- Email and SMS reminders.
- Reminders other than preparation reminders for planned meals, such as shopping or cooking reminders. The shopping list is covered by #39 and #40.
- What happens to already scheduled or pending reminders when a preparation step of a recipe is edited or deleted after the meal is planned.
- What happens to a reminder that is not marked as done when the meal time arrives.
- What happens to pending reminders, and to the history of reminders already done, when a whole recipe is deleted.
- What happens to a person's pending reminders and done-reminder history when that person leaves the household, and who can still see them.
- How the meal time used to calculate the reminder is determined, for example a fixed time per meal type (breakfast, lunch, dinner) or a time chosen when planning.
- Whether a reminder whose calculated time falls in the early hours is sent at that time or held until a reasonable hour, and what that hour would be.
- Whether a recipe with several preparation steps that share the same reminder time sends one reminder per step or a single grouped one.

## Confirmed decisions
- Who receives the reminder: both people in the household (the owner and their partner) receive the reminder for each preparation step.
- How a meal's preparation is defined: a preparation step is written in the recipe as a short text plus the hours of lead time before the meal at which it must be done. Either person in the household can add, edit or delete preparation steps in a recipe.
- When the reminder arrives: it is sent at the time calculated by subtracting the lead hours from the meal time. When a recipe with a preparation step is planned in the menu, both people receive the reminder at that moment. The lead time must be between 1 and 72 hours, and any other value shows an error message and the step is not saved. If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is arriving late.
- Expected benefit: the two people no longer discover on the day of the meal that they forgot to prepare something.
- Success criterion: the two people no longer discover on the day of the meal that they forgot to prepare something.
- Scope: only preparation reminders for planned meals are included. The shopping list stays in #39 and #40.
- Channel: reminders are sent only as in-app notifications. Email or SMS reminders are out of scope.
- Changes and completion: either person can mark a reminder as done, and it then disappears for both. If the meal is removed from the menu or moved to another day, its pending reminders are cancelled or moved accordingly.

## Open questions
- The exclusion on how the meal time is determined leaves the story without a clear meaning as it stands. The reminder is calculated by subtracting the lead time from the meal time, so where does that time come from (a fixed time per meal type, a time chosen when planning, or a time defined by the story "Plan the weekly menu")? Can we confirm that this time is defined in another story, or should it be included here?
