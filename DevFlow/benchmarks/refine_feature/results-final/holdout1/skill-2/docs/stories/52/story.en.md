# Keep a history of cooked meals and rate them

**Work item:** #52 (no link available; no tracker access in this run). Parent epic: #33
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to keep a history of the meals we have cooked, with my own rating and note, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem

- From the tracker: work item #52 has only a title and no description.
- From epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu (recipes assigned to days of the week, lunch and dinner) and obtain a shopping list from it. The app is mostly used on a phone, often in the kitchen.
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book", #53 "Suggest meals for the week".
- Success, as stated by the user: the household can easily remember what they cooked recently and which meals they both liked.

## Business rules

- The meal history is shared by the whole household: both people see the same history.
- Either person of the household can mark a planned meal as cooked.
- Only meals marked as cooked appear in the history.
- A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as its recipe exists in the recipe book.
- A meal cannot be recorded with a future date. The person sees a message explaining that only meals already cooked can be recorded.
- Each person gives their own rating from 1 to 5 stars. The history shows both ratings separately, with no average.
- A rating is optional. A person can change their own rating at any time, never the other person's.
- Each person can add one short note per cooked meal, up to 200 characters.
- Either person can remove a history entry recorded by mistake. Its ratings and notes are removed with it.
- The history shows the most recent meals first and keeps everything, with no time limit.

## Acceptance criteria

### Happy path

- Given a meal on the planned menu, when either person marks it as cooked, then it appears in the history that both people see.
- Given a recipe in the recipe book that was not on the menu, when a person records it as cooked on a past date, then it appears in the history on that date.
- Given a meal in the history, when a person rates it from 1 to 5 stars, then the history shows that person's rating next to the other person's, with no average.
- Given a meal in the history that this person already rated, when they change the rating, then only their own rating changes.
- Given a meal in the history, when a person adds a note of up to 200 characters, then the note is kept with the meal.
- Given several cooked meals, when a person opens the history, then the most recent appear first and older ones are still there.
- Given a meal in the history that nobody rated, then it is shown without ratings and nothing is required.
- Given an entry recorded by mistake, when either person removes it, then the entry disappears from the history together with its ratings and notes.

### Errors

- Given a person recording a meal, when they choose a future date, then it is not recorded and they see a message explaining that only meals already cooked can be recorded.
- Given a recipe that is not in the recipe book, then it cannot be recorded as cooked.
- Given a note longer than 200 characters, then it is not accepted.

### Edge cases

- Given a meal in the history, then a person cannot change the other person's rating or note.

## Out of scope

- Confirmed: using ratings to suggest future meals (sibling story #53).
- Confirmed, "out of scope for now": choosing lunch or dinner for a meal recorded outside the menu.
- Confirmed, "out of scope for now": a view from a recipe with how many times it was cooked and its ratings.
- Confirmed, "out of scope for now": changing the date of an entry, and any rule about recording the same recipe twice on one day. The story defines no behavior for these.
- Confirmed, "out of scope for now": photos.
- Confirmed, "out of scope for now": editing or deleting a note once saved. The story defines no behavior for it; removing a whole entry still removes its notes.
- Confirmed, "out of scope for now": whether a meal cooked today can be recorded. The story only defines that future dates are rejected; it does not define the treatment of today.

## Confirmed decisions

- Ratings are individual, one per person, with no average. They are optional, from 1 to 5, and only their owner changes them.
- Both people can mark a planned meal as cooked, record an off-menu meal on a past date and remove an entry.
- Future dates are rejected with an explanatory message.
- Notes are in scope: one per person per meal, up to 200 characters. This replaces the earlier proposal that left notes out of scope.
- The history is shared by the household, most recent first, and keeps everything.
- The items listed as out of scope were closed in rounds 2 to 4.
- Notes are part of the shared history, so both people see both notes (read from "both people see the same history"; the user may correct it).

## Pending proposals

None.

## Open questions

None blocking.

Non-blocking:

- Wording of the error messages (future date, note too long) can be defined during planning.

## Dependencies

- "Plan the weekly menu" and "Shared recipe book": the history refers to planned meals and to recipes.
- #53 "Suggest meals for the week" may use this history later; it is not part of this story.
