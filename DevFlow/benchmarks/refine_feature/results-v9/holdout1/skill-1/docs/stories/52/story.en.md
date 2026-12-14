# Keep a history of cooked meals and rate them

**Work item:** #52 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a member of a household that shares meal planning, I want to keep a history of the meals we have cooked and rate them, so that we can remember what we cooked and how much each of us liked it.

## Context and problem

- From the work item (#52): only the title, "Keep a history of cooked meals and rate them". There is no description.
- From the parent epic (#33, "Shared household meal planning and shopping"): two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The app is mostly used on a phone, often in the kitchen. A planned menu assigns recipes to days of the week (lunch and dinner).
- Sibling items, by title only: #39 "Generate a shopping list from the weekly menu", #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book", #53 "Suggest meals for the week".

## Business rules

- The meal history belongs to the household. Both people see the same history.
- A meal enters the history by marking a planned menu entry (a recipe on a day, lunch or dinner) as cooked. A recipe can also be recorded as cooked without being on the menu, with a date.
- Each person gives their own rating, from 1 to 5 stars. A rating is optional: a meal can be recorded as cooked without a rating and rated later.
- A person can change their own rating at any time, and never the other person's rating.
- Each person can add one short note per cooked meal, up to 200 characters.
- The history shows the ratings of both people separately. It does not show an average.
- Either person can remove a history entry that was recorded by mistake. Removing it also removes its ratings and notes.
- The history shows the most recent meals first and keeps everything, with no time limit.

## Acceptance criteria

### Happy path

- Given a planned menu entry that has not been cooked, when either person marks it as cooked, then it appears in the shared history, and both people can see it.
- Given a recipe that was not on the menu, when either person records it as cooked on a date, then it appears in the shared history on that date.
- Given an entry in the history, when a person rates it from 1 to 5 stars, then the history shows that person's rating next to the entry.
- Given an entry in the history, when a person adds a note of up to 200 characters, then the history shows that note next to the entry, as that person's note.
- Given an entry that a person has already rated, when that person changes their rating, then the history shows the new rating and no longer shows the old one.
- Given an entry that both people have rated, when either of them looks at the history, then both ratings are shown separately and no average is shown.
- Given an entry that nobody has rated, when it is shown in the history, then it appears as cooked with no rating, and it can be rated later.
- Given several entries, when the history is opened, then the most recent meals are first, and older entries are still there, however old they are.

### Errors

- Given an entry recorded by mistake, when either person removes it, then it disappears from the history together with its ratings and notes.
- Given an entry rated by the other person, when a person tries to change that rating, then they cannot, and the rating stays as it was.
- Given a note longer than 200 characters, when a person tries to save it, then it is not saved and the person is told the limit.

### Edge cases

- Given an entry with a rating from only one person, when it is shown, then it shows that one rating and no rating for the other person.
- Given an entry where a person already has a note, when that person tries to add another note, then the entry still has only one note from that person.

## Out of scope

- Using ratings to suggest future meals (belongs to #53).
- Editing the date of a history entry.
- Statistics or charts, and photos of the meals.
- Defining what happens to a planned menu entry when its history entry is removed.

## Confirmed decisions

- Each person has their own rating; there is no shared rating.
- Meals enter the history from the planned menu or by recording a recipe cooked outside the menu.
- Rating is 1 to 5 stars, optional, and can be given later.
- A person can change their own rating at any time and never the other person's.
- Each person has one note per cooked meal, up to 200 characters.
- The history is shared, shows both ratings separately with no average, lets either person remove an entry (with its ratings and notes), is ordered newest first and has no time limit.
- Out of scope for now: suggestions from ratings (#53), editing the date of an entry, statistics and photos, and the state of the planned menu entry when its history entry is removed.

## Pending proposals

None.

## Open questions

None.

## Dependencies

- Needs the "Shared recipe book" (recipes to refer to) and "Plan the weekly menu" (planned entries to mark as cooked).
- #53 "Suggest meals for the week" may use this history later. It is not part of this story.
