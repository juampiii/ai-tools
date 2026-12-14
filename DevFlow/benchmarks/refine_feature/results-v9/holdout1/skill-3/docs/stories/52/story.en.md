# Keep a history of cooked meals and rate them

**Work item:** #52 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As a member of a household (the owner or their partner), I want to keep a history of the meals we have cooked and rate them, so that we remember what we cooked and how much each of us liked it.

## Context and problem

- From the work item: only the title, "Keep a history of cooked meals and rate them". There is no description.
- From the parent epic #33 ("Shared household meal planning and shopping"): two people, the owner and their partner, share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone, often in the kitchen. A planned menu assigns recipes to days of the week (lunch and dinner).
- Sibling items (titles only): #39 Generate a shopping list from the weekly menu; #40 Manage the household shopping list; Plan the weekly menu; Shared recipe book; #53 Suggest meals for the week.
- Context from the tracker is input only; only what appears under "Confirmed decisions" is a rule.

## Business rules

1. The history is shared by the whole household: both people see the same history, with all entries, ratings and notes.
2. A meal enters the history in one of two ways: by marking a meal from the planned menu as cooked, or by recording a meal that was not on the menu.
3. A recorded meal must be a recipe that exists in the recipe book.
4. A meal can be recorded with a past date. It cannot be recorded with a future date: the user sees a message explaining that only meals already cooked can be recorded.
5. Each person gives their own rating, from 1 to 5 stars. A rating is optional: a meal can be saved as cooked without a rating and rated later. A person can change their own rating at any time and can never change the other person's rating.
6. The history shows both people's ratings separately, each attributed to its person. There is no average and no single shared rating.
7. Each person can add one short note per cooked meal, up to 200 characters. Both people can read it.
8. Either person can remove a history entry that was recorded by mistake. Removing an entry also removes its ratings and notes.
9. The history shows the most recent meals first and keeps everything, with no time limit.

## Acceptance criteria

### Happy path

- Given a meal on the planned menu that has been cooked, when a person marks it as cooked, then it appears in the history.
- Given a recipe in the recipe book that was cooked on a past date and was not on the menu, when a person records it with that date, then it appears in the history on that date.
- Given an entry in the history, when each person gives their own rating from 1 to 5 stars, then the history shows both ratings separately, each attributed to its person, and no average.
- Given an entry with no rating, when a person rates it later, then the rating appears on that entry.
- Given an entry with a rating from each person, when a person changes their own rating, then only their rating changes and the other person's stays as it was.
- Given a cooked meal, when a person adds a short note of up to 200 characters, then both people see that note on the entry, attributed to its author.
- Given several entries, when a person opens the history, then the most recent meals appear first and older entries, however old, are still there.

### Errors

- Given a person recording a meal, when the date is in the future, then it is not recorded and a message explains that only meals already cooked can be recorded.
- Given a person writing a note, when it has more than 200 characters, then it is not saved. How the limit is shown to the person is not a business decision and is settled during planning (non-blocking).

### Edge cases

- Given an entry recorded by mistake, when either person removes it, then the entry disappears from the history together with its ratings and notes.
- Given an entry rated by the other person, when a person looks for a way to change that rating, then there is none: only their own rating can be changed.

*(Criteria for the pending proposals below will be added once they are confirmed.)*

## Out of scope

- Using ratings to suggest future meals (belongs to sibling story #53).
- Recording whether a cooked meal was lunch or dinner ("out of scope for now").
- A per-recipe summary of the history (such as how many times a recipe was cooked) ("out of scope for now").
- Any change to the weekly menu or the shopping list caused by marking a meal as cooked ("out of scope for now").
- Special rules about repeats, such as limiting how many times the same recipe can be recorded or recording it twice on the same day ("out of scope for now").
- Changing the date of an entry that is already saved ("out of scope for now"). An entry recorded with a wrong date is handled by removing it (rule 8) and recording it again.

## Confirmed decisions

- Each person rates separately and the household sees both ratings (round 1, proposal 1: "ok").
- A meal enters the history by marking a planned meal as cooked, or by adding a recipe cooked without being planned, with a past date as long as the recipe exists in the recipe book (round 1, proposal 2: "ok" and answer 4).
- Rating is 1 to 5 stars and can be left out and given later (round 1, proposal 3: "ok"; round 2, answer 1).
- No future dates, with an explanatory message (round 1, answer 4; repeated in round 2).
- Either person can remove an entry recorded by mistake, and its ratings and notes go with it (round 1, answer 4).
- The history is newest first, keeps everything with no time limit, shows both ratings separately and has no average. This replaces the average rating of an earlier proposal (round 1, answer 5; repeated in round 2).
- A person can change their own rating at any time, never the other's (round 2, answer 1).
- One short note per person per cooked meal, up to 200 characters, visible to both because the history is shared (round 2, answers 1 and 2). This replaces the earlier idea of a comment attached to a rating.
- Lunch or dinner is not recorded; out of scope for now (round 2, answer 3).
- Changing the date of a saved entry is out of scope for now (round 3, answer 2).
- A per-recipe summary and changes to the weekly menu or the shopping list are out of scope for now (round 5, answer 2).
- Rules about repeated recordings of the same recipe are out of scope for now (round 4, answer 2).
- The 200-character limit on a note is confirmed again (round 3, answer 4), so a longer note is not saved.

## Pending proposals

Round 6 (pending confirmation). The last reply restated earlier decisions and did not answer this point, so it stays open:

1. **Own rating and note after saving.** A person can remove their own rating (back to unrated) and edit or delete their own note at any time, never the other person's. A note can exist without a rating. (Only "change my own rating at any time" is confirmed so far.) The user can also answer "out of scope for now", which records these three abilities as excluded.

## Open questions

Blocking, because it can change what each person can do:

1. Can a person remove their own rating, edit or delete their own note, and can a note exist without a rating? (proposal 1)

## Dependencies

- Marking a planned meal as cooked depends on the weekly menu ("Plan the weekly menu"). Recording a meal depends on the recipe book ("Shared recipe book"), since every entry refers to an existing recipe.
- #53 "Suggest meals for the week" may later use the ratings. That is not part of this story.
