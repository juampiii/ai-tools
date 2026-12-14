# Keep a history of cooked meals and rate them

**Work item:** #52 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of a household (the owner or their partner), I want to keep a history of the meals we have cooked and rate them, so that we can easily remember what we cooked recently and which meals we both liked.

## Context and problem

- From the tracker: work item #52 has only a title, no description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone, often in the kitchen. A planned menu assigns recipes to days of the week (lunch and dinner).
- Sibling items (titles only): #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book", #53 "Suggest meals for the week".
- From the user: the household wants to remember what it cooked recently and which meals both people liked.

## Business rules

1. The history belongs to the household. Both people see the same history.
2. Either person can mark a planned meal as cooked. Only meals marked as cooked appear in the history.
3. A meal can also be recorded as cooked on a past date even if it was not on the menu, as long as the recipe exists in the recipe book.
4. A meal cannot be recorded with a future date. The user sees a message explaining that only meals already cooked can be recorded.
5. Each person gives their own rating from 1 to 5 stars. The history shows both ratings separately, with no average.
6. A rating is optional. A person can change their own rating at any time and never the other person's rating.
7. Each person can add one short note per cooked meal, up to 200 characters.
8. Either person can remove a history entry that was recorded by mistake. The ratings and notes of that entry are removed with it.
9. The history shows the most recent meals first and keeps everything, with no time limit.
10. A planned meal can be marked as cooked only if its day is today or earlier. For a later day the user sees the same message as in rule 4. Today is allowed.

## Acceptance criteria

### Happy path

- Given a planned meal whose day is today or earlier, when either person marks it as cooked, then it appears in the household history, visible to both people.
- Given a recipe that exists in the recipe book and was not on the menu, when a person records it as cooked on a past date, then it appears in the history.
- Given a meal in the history, when a person gives it a rating from 1 to 5 stars, then the history shows that rating as theirs, separate from the other person's rating.
- Given a meal that both people rated, when either opens the history, then both ratings are shown separately and no average is shown.
- Given a meal rated by a person, when that person changes their rating, then the history shows the new rating and the other person's rating is unchanged.
- Given a meal in the history, when a person adds a note of up to 200 characters, then the note is saved for that person and that meal.
- Given several meals in the history, when either person opens it, then the most recent meals come first and the older ones are still there, however old they are.
- Given a history entry recorded by mistake, when either person removes it, then the entry disappears from the history together with its ratings and notes.

### Errors

- Given a person recording a meal on a future date, when they try to save it, then it is not recorded and they see a message explaining that only meals already cooked can be recorded.
- Given a planned meal whose day is later than today, when a person tries to mark it as cooked, then it is not added to the history and they see the same message.
- Given a note longer than 200 characters, when a person tries to save it, then it is not saved and they are told that the limit is 200 characters.

### Edge cases

- Given a planned meal that nobody has marked as cooked, when either person opens the history, then it does not appear.
- Given a meal that nobody has rated, when either person opens the history, then it appears without ratings.
- Given a meal rated by only one person, when either opens the history, then only that rating is shown and no average is calculated.
- Given a planned meal for today, when a person marks it as cooked, then it is accepted.
- Given a person viewing a meal, when they look to change a rating, then they can change only their own and never the other person's.

## Out of scope

- Using ratings to suggest future meals. It belongs to sibling story #53.
- Extra views of the history: a view per recipe (times cooked, all its ratings) and filters. The history is a list.
- Changing the menu or the shopping list, and extra data such as photos or cooking time.
- Editing or deleting a note after it is written.
- Choosing lunch or dinner when recording a meal that was not on the menu, and rules about recording the same recipe twice for the same day and meal.
- Any change to the menu when a history entry is removed.

## Confirmed decisions

- Shared household history, each person rates on their own.
- A meal enters the history by being marked as cooked from the menu, or recorded on a past date from the recipe book. Future dates are rejected with an explanatory message.
- 1 to 5 stars per person, optional, editable only by its owner. One note of up to 200 characters per person and meal. Both ratings are shown without an average.
- Either person can remove an entry, with its ratings and notes. The newest meals come first and nothing expires.
- Success is that the household can easily remember what it cooked recently and which meals both liked. Suggestions are out of scope (#53).
- A planned meal can be marked as cooked only if its day is today or earlier.
- The four remaining proposals (extra views and exclusions, note editing, details of recording a meal without a menu, effect on the menu of removing an entry) were declared "out of scope for now" and moved to Out of scope. The story sets no rules for them.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- "Plan the weekly menu": the history starts from the planned meals (rule 2).
- "Shared recipe book": every entry refers to a recipe in the recipe book (rule 3).
- #53 "Suggest meals for the week" may use this history later. It is not part of this story.
