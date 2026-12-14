# Remind to prepare something ahead for a planned meal

**Work item:** #41 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As a member of a household that plans its weekly menu, I want to be reminded to prepare something ahead (for example, soaking lentils or defrosting chicken) for a meal I have planned, so that I do not find out too late and can cook the meal as planned.

_The role is a working assumption drawn from the epic (two people sharing a household); the user has not objected to it._

## Context and problem

- From the epic #33 ("Shared household meal planning and shopping"): two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. The app is mostly used on a phone.
- From the epic #33: some recipes need something done in advance, for example "dejar las lentejas en remojo" or "descongelar el pollo".
- From work item #41: the description contains only the title.
- Problem: if nobody remembers the advance preparation, the planned meal cannot be made on time.
- Sibling items (titles only): #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book".

## Business rules

1. A recipe can have up to three preparation steps. Each step is a short text plus how many hours before the meal it must be done.
2. The advance time must be between 1 and 72 hours. Any other value shows an error message and the step is not saved.
3. When a recipe with a preparation step is planned in the menu, both household members receive a reminder at the calculated time (the meal time minus the advance time).
4. If the calculated reminder time has already passed when the meal is planned, the reminder is sent immediately and says it is late.
5. Reminders are notifications inside the app only. Email and SMS are not used.
6. Both members see the same reminders. Either one can mark a preparation as done, and the other one sees it as done.
7. If the meal is removed from the menu, its pending reminders are cancelled. If the meal is moved to another day, its pending reminders are moved accordingly.
8. A reminder already marked as done stays done if the meal is moved, and is not sent again.
9. Either person in the household can add, edit or remove preparation steps in a recipe.

## Acceptance criteria

### Happy path

- Given a recipe with the step "soak the lentils" set to 12 hours before, when the recipe is planned in the menu for a future meal, then both people receive the reminder "soak the lentils" at the meal time minus 12 hours.
- Given a recipe with two preparation steps, when it is planned in the menu, then both people receive one reminder for each step, each at its own calculated time.
- Given a recipe in the household, when either person adds, edits or removes one of its preparation steps, then the change is saved and both people see it.
- Given a pending reminder, when one person marks it as done, then the other person also sees it as done.
- Given a planned meal with a pending reminder, when the meal is moved to another day, then the reminder is moved to the new calculated time.

### Errors

- Given a preparation step being saved, when the advance time is below 1 or above 72 hours, then an error message is shown and the step is not saved.

### Edge cases

- Given a recipe with a preparation step, when it is planned in the menu and the calculated reminder time has already passed, then the reminder is sent immediately and is marked as late.
- Given a planned meal with pending reminders, when the meal is removed from the menu, then its pending reminders are cancelled.

## Out of scope

- Email and SMS reminders (confirmed).
- Reminders to buy ingredients: buying is handled by the shopping list stories #39 and #40 (confirmed).
- Changes to how the menu is planned, and adding preparation steps to the shopping list (confirmed, "out of scope for now").
- A dedicated place in the app to see pending reminders, such as "what to prepare today" (confirmed, "out of scope for now"). Only notifications are in scope.
- What happens to reminders already created when a preparation step is edited or deleted in the recipe afterwards (confirmed, "out of scope for now"). The behaviour is not defined by this story.

## Confirmed decisions

- A preparation step is defined in the recipe, as short text plus hours before the meal (round 1, proposal 1 and the user's description).
- Either person can add, edit or remove preparation steps, and a recipe has at most three of them (round 4).
- The advance time is in hours, between 1 and 72, with an error message and no saving outside that range.
- Both people receive the reminder when the recipe is planned. If the time has already passed, it is sent immediately and says it is late.
- Notifications inside the app only.
- Both members see the same reminders; either one can mark one as done (round 1, proposal 4).
- Removing or moving a meal cancels or moves its pending reminders.
- A reminder already done stays done when the meal is moved (round 2, proposal 2).
- Rule 7 stands as written: when a meal is moved, its pending reminders are moved accordingly. The user restated it in round 3 and did not ask for a lateness rule for moved meals, so that behaviour is not defined by this story (it was left out of scope).

## Pending proposals

Round 4 (pending confirmation):

1. **Fourth step.** When someone tries to add a fourth preparation step to a recipe, an error message is shown and the step is not saved, as with an advance time outside 1 to 72 hours. (The user restated the limit of three in round 5 but did not say what happens beyond it, so this stays pending. It does not block: it can be settled during planning if no one decides sooner.)

## Open questions

1. **What time does a planned meal have?** It blocks, because the reminder time is "meal time minus hours" and the story does not say whether a meal has a time or only a day and a type (lunch, dinner). No source and no proposal.
   The user answered "out of scope for now" three times, but the reminder time cannot be calculated without a meal time, so it cannot be left out of this story. It stays open and blocking until the user says how a meal's time is known. The story is paused with this question unresolved and is not ready for technical planning.
2. **Whole hours.** The user answered "out of scope for now" to the proposal that the advance time is a whole number of hours, so it is not decided whether values such as 1.5 are valid. It does not block; it can be settled during planning if no one decides sooner.
3. Whether the preparation step belongs to this story or to "Shared recipe book" is treated as part of this story. The user answered "out of scope for now" in round 5, so it stays that way. It does not block.

## Dependencies

- "Plan the weekly menu" and "Shared recipe book": this story needs planned meals and recipes to exist. Their detail is not known.
