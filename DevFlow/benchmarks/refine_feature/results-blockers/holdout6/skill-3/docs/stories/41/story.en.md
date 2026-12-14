# Remind to prepare something ahead for a planned meal

**Work item:** #41 (no link available; tracker not accessible in this run)
**Status:** Needs refinement

## User story

As a member of a household that plans its weekly menu, I want to write the advance preparation a recipe needs and be reminded in time when that recipe is planned, so that I do not reach mealtime without the preparation done (for example, lentils left to soak or chicken defrosted).

## Context and problem

- From the work item #41: only the title, "Remind to prepare something ahead for a planned meal". No description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The app is mostly used on a phone.
  - Some recipes need something done in advance (for example "dejar las lentejas en remojo" or "descongelar el pollo").
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book". This story must not overlap with them.

Problem: a planned meal can be ruined if the advance preparation is forgotten, because by the time the meal is near it is too late.

## Business rules

1. A recipe can have preparation steps. Each step is a short text plus how many hours before the meal it must be done.
2. A recipe can have at most three preparation steps.
3. The advance time of a step must be between 1 and 72 hours. Any other value shows an error message and the step is not saved.
4. Either person in the household can add, edit or remove the preparation steps of a recipe.
5. When a recipe with preparation steps is planned in the menu, both people in the household receive a reminder for each step, at the time calculated as the meal time minus the step's advance time.
6. If the reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
7. Reminders are sent only as notifications inside the app. Email and SMS are not used.
8. Either person can mark a reminder as done, and then it disappears for both.
9. If the meal is removed from the menu, its pending reminders are cancelled. If the meal is moved to another day, its pending reminders are moved accordingly.

## Acceptance criteria

### Happy path

- Given a recipe, when either person adds a preparation step with a short text and an advance time of 12 hours, then the step is saved in the recipe.
- Given a recipe with a preparation step of 12 hours, when the recipe is planned in the menu and the reminder time is still in the future, then at the calculated time both people receive a notification inside the app with the step's text.
- Given a pending reminder, when either person marks it as done, then it disappears for both people.
- Given a planned meal with pending reminders, when the meal is removed from the menu, then its pending reminders are cancelled.
- Given a planned meal with pending reminders, when the meal is moved to another day, then the pending reminders are moved accordingly.

### Errors

- Given a preparation step being saved, when the advance time is less than 1 or more than 72 hours, then an error message is shown and the step is not saved.
- Given a recipe that already has three preparation steps, when someone tries to add a fourth, then it is not added. *(The message is not defined yet; it is left undecided.)*

### Edge cases

- Given a recipe with a preparation step, when it is planned and the reminder time has already passed, then the reminder is sent immediately and says it is late.

## Out of scope

- Confirmed: reminders by email or SMS.
- Confirmed: reminders to buy ingredients; buying is handled by the shopping list stories #39 and #40.

## Confirmed decisions

- The story is written in English; the conversation is in Spanish (user's instruction for this run).
- The story is saved in `docs/stories/41/` of the current folder, without story branches.
- Writing and editing preparation steps in the recipe is part of this story (replaces the earlier proposal that it belonged to the recipe book).
- The reminder time is calculated from the step's advance time in hours, not from a time of day chosen by the household (replaces the earlier proposal of a daily reminder time).
- Both people receive the reminders (confirmed with "ok").
- Late reminders are sent immediately and marked as late.
- A reminder marked as done by either person disappears for both.
- Removing a meal cancels its pending reminders; moving it moves them.
- Reminders are notifications inside the app only; no email, no SMS.
- Defining the time of a meal is out of scope for this story (answer to "what time does a planned meal have?": "out of scope for now").

## Pending proposals

Round 4 (all **pending confirmation**):

1. **Meal time comes from the menu (blocking).** Since defining the time of a meal is out of scope here, the reminder is calculated from the time that the menu gives to the planned meal (defined in "Plan the weekly menu"). This story only subtracts the step's advance time from it. If the menu gives no time for a meal, this story cannot calculate the reminder and the dependency must be resolved first.
2. **Closed app (blocking).** Reminders are shown inside the app when it is open (in a list of pending reminders); the story does not require notifying people while the app is closed.

Still not decided and not applied (the earlier numbered replies could not be matched to them): a reminder not marked as done, a meal moved so that the reminder time has already passed, a recipe edited after it was planned, a meal whose time has already passed when it is planned, the message for a fourth step, and existing recipes. They stay undecided until the user names them.

## Open questions

All blocking unless stated, because each can change the rules or the acceptable result:

1. **Where does the meal time come from? (blocking)** The reminder time is the meal time minus the advance time. If this story does not define the meal time, someone else must (see proposal 1). Without a meal time the core rule cannot work.
2. **Closed app (blocking).** The answer "only notifications inside the app" does not say whether people must be notified while the app is closed (see proposal 2).
3. **Do the 1 to 72 hour limits and the three-step limit apply to existing recipes?** Not blocking if there are no existing recipes with steps. Not answered.

The user paused the refinement here and asked to save what is confirmed and leave the rest as open questions. The story stays **Needs refinement** because questions 1 and 2 are blocking and are not confirmed. Next step: confirm proposals 1 and 2 of round 4 (or decide otherwise), then mark it ready.

## Dependencies

- "Plan the weekly menu": the reminders depend on which meal is planned, on which day and at what time (see open question 1).
- "Shared recipe book": the preparation steps are part of the recipes and are edited from there.
