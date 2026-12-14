# Download and delete my data when I leave the app

**Work item:** #57 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As a person who uses the app as part of a household, I want to download my data and delete it when I leave the app, so that I keep a copy of what I created and nothing of mine remains in the app afterwards.

## Context and problem

- From the tracker: the work item has only a title, "Download and delete my data when I leave the app". No description.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items, by title only: #40 "Manage the household shopping list"; "Plan the weekly menu"; "Shared recipe book"; #58 "Invite a partner to the household".
- Much of the content is shared between the two people, so the story has to say what belongs to the person who leaves and what stays for the household.

## Business rules

- Only the person who is leaving can download or delete their own data. Nobody else in the household can do it for them.
- The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app. It does not contain the shopping list.
- Leaving deletes the person's account and personal data. Shared household content stays for the partner who remains. When the last member leaves, all the household content is deleted.
- Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them.
- The household's menus and shopping list are not deleted when one person leaves.
- Before deletion, the person must confirm by typing their email address. If it does not match, nothing is deleted and an error message is shown.
- Deletion is permanent and cannot be undone. The app warns about this before the person confirms.
- If the owner leaves and the partner stays, the partner automatically becomes the owner of the household.
- A person can request the download at most once per day. A second request on the same day shows a message telling them to try again tomorrow.

## Acceptance criteria

### Happy path

- Given a person who is a member of a household, when they download their data, then they receive a file they can open and read without the app, with their profile, the recipes they created and the menus they planned.
- Given a person who wants to leave, when they confirm the permanent-deletion warning and type their own email address correctly, then their account and personal data are deleted.
- Given a person who has left, when the partner who remains opens the shared recipe book, then the recipes the person created are still there and show no creator.
- Given a person who has left, when the partner who remains opens the household menus and shopping list, then they are still there.

### Errors

- Given a person who is deleting their data, when the email they type does not match their email, then nothing is deleted and an error message is shown.
- Given a person who already requested the download today, when they request it again the same day, then no new file is given and a message tells them to try again tomorrow.

### Edge cases

- Given an owner who leaves while the partner stays, then the partner becomes the owner of the household without any extra step.
- Given the last member of a household who leaves, then all the household content is deleted along with their data.

## Out of scope

- Deleting a household while both people stay.
- Recovering an account after deletion.
- Moving the data to another app, and downloading or deleting only part of the data (read from the round 2 reply 3, "Out of scope for now"; please correct me if it meant something else).
- Retention: any legal duty or waiting period before the final deletion. Read from the round 3 reply 5, "Out of scope for now", given by position to the retention question. So in this story the deletion is immediate and permanent, with no waiting period.
- What happens when a download fails (whether it counts toward the daily limit, and whether it blocks the deletion), and what "a day" means for the limit (calendar day, time zone). Read from the round 3 and round 4 replies 2 and 3, "Out of scope for now", given twice. The story does not define them, so the team should know that the planning will have to settle them.
- Offering the download when the deletion starts: the download and the deletion are separate actions in this story. Read from the round 5 reply 1, "Out of scope for now".

## Confirmed decisions

- Everything in "Business rules" and in the criteria above comes from the user's replies in round 1, including "ok" to the household proposal (proposal 3: shared content stays, and the last member leaving deletes all household content).
- The download holds profile, created recipes and planned menus only. This replaces the earlier proposal that included the shopping list.
- Round 2 reply: the download can be requested once per day, with a "try again tomorrow" message on a second request.

## Pending proposals

None. The user stopped the refinement; the last proposal is now an open question.

## Open questions

- **Menus the person planned** *(blocking)*: after the person leaves, do the menus they planned keep showing who planned them? Proposal, not confirmed: they stay in the household without showing who planned them, as with recipes. That the household's menus stay is already confirmed; only the attribution is open. It blocks closing because it changes what the partner sees.

## Dependencies

- #58 "Invite a partner to the household": it defines how a second person joins a household and who is the owner, which the ownership rule relies on.
- "Shared recipe book", "Plan the weekly menu" and #40 "Manage the household shopping list": they define the content that stays or is deleted.
