# Remind to prepare something ahead for a planned meal

**Work item:** #41 (no link available; no tracker access in this run). Parent epic: #33 "Shared household meal planning and shopping".
**Status:** Ready for technical planning

## User story

As a member of a household that plans its meals together, I want to be reminded to prepare something ahead for a planned meal, so that I do not find out too late that I should have started earlier.

## Context and problem

- From the work item #41: only the title, "Remind to prepare something ahead for a planned meal". No description.
- From the parent epic #33: two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone. Some recipes need something done in advance (for example "dejar las lentejas en remojo" or "descongelar el pollo").
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book".
- Problem: a planned meal can need preparation long before cooking, and nothing tells the household when to start it.

## Business rules

1. Both members of the household have the same rights and are treated the same way.
2. A recipe can have up to three preparation steps. Each step is a short text plus the number of hours before the meal at which it must be done.
3. The advance time must be between 1 and 72 hours. Any other value shows an error message and the step is not saved.
4. When a recipe with preparation steps is planned in the menu, both people receive a reminder for each step at the calculated time (meal time minus the advance hours).
5. Reminders are sent only as notifications inside the app. Email and SMS reminders are out of scope.
6. Either person can mark a reminder as done, and then it disappears for both.
7. If the meal is removed from the menu or moved to another day, its reminders are cancelled or moved with it.
8. If a meal is planned when the start time of a step has already passed, the reminder appears immediately marked as late. It is not dropped.

## Acceptance criteria

### Happy path

- Given a recipe with the step "dejar las lentejas en remojo" 12 hours before, when it is planned in the menu, then both people receive the reminder 12 hours before the meal.
- Given a reminder shown to both people, when one of them marks it as done, then it disappears for both.
- Given a recipe with up to three steps, when the user saves it with each advance time between 1 and 72 hours, then all steps are saved.

### Errors

- Given a step with an advance time below 1 or above 72 hours, when the user tries to save it, then an error message is shown and the step is not saved.
- Given a recipe that already has three steps, when the user tries to add a fourth, then it is not added and the user is told the maximum is three.

### Edge cases

- Given a planned meal with a reminder, when the meal is removed from the menu, then its reminders are cancelled.
- Given a planned meal with a reminder, when the meal is moved to another day, then the reminder is moved to the new calculated time.
- Given a recipe planned when the start time of a step has already passed, when it is added to the menu, then the reminder appears immediately marked as late.

## Out of scope

- Email and SMS reminders.
- Alerts outside the app: reminders are only notifications inside the app.
- Reminders to buy ingredients: buying is handled by the shopping list stories #39 and #40.
- Quiet hours: no rule to hold or delay reminders.
- Reminders that are not marked as done: no behaviour is defined for them, and there is no snooze.
- Several planned meals of the same recipe, and editing a recipe after it was planned: no behaviour is defined.
- How a planned meal gets its time: not defined in this story.

## Confirmed decisions

- Role: household member, both partners with the same rights.
- Preparation step defined in the recipe as short text plus hours before the meal, at most three per recipe, between 1 and 72 hours, error message and no saving if invalid.
- Both people receive the reminder at the calculated time.
- Reminders only as notifications inside the app; email and SMS out of scope.
- Either person marks a reminder as done and it disappears for both.
- Plan changes cancel or move reminders; a late reminder appears immediately marked as late.
- Quiet hours, unmarked reminders, repeated or edited recipes, and the origin of the meal time were left out of scope for now (the user said so twice for the meal time).
- Reminders to buy ingredients are not part of this story; #39 and #40 handle buying.

## Pending proposals

None.

## Open questions

None that block. Non-blocking, to be checked during technical planning: the calculated time needs a meal time, and the user left how a meal gets its time out of this story, so planning must verify what "Plan the weekly menu" provides.

## Dependencies

- "Shared recipe book": preparation steps belong to recipes.
- "Plan the weekly menu": reminders depend on which meals are planned and on which day. The calculated time also needs a meal time from the menu; its definition is outside this story.
