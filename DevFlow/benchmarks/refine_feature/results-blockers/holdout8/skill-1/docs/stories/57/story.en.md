# Download and delete my data when I leave the app

**Work item:** #57 (no link available; no tracker access in this run)
**Status:** Ready for technical planning

## User story

As a household member who uses the app, I want to download my data and have it deleted when I decide to leave, so that I can take my data with me and be sure it is gone from the app, without harming what the other person still uses.

## Context and problem

- From the work item #57: only the title, "Download and delete my data when I leave the app". There is no description.
- From the parent epic #33, "Shared household meal planning and shopping":
  - Two people (the owner and their partner) share one household and speak Spanish.
  - They keep recipes, plan the week's menu and obtain a shopping list from it.
  - The list is used on a phone in the supermarket.
  - Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Siblings, by title only: #40 "Manage the household shopping list", "Plan the weekly menu", "Shared recipe book", #58 "Invite a partner to the household".
- The data is shared by two people, so leaving has to separate what is personal (downloaded and deleted) from what belongs to the household (stays for the person who remains).

## Business rules

1. Only the person who is leaving can download or delete their own data. Nobody else in the household can do it for them.
2. If the owner leaves and the partner stays, the partner automatically becomes the owner of the household.
3. If the last person in the household deletes their data, the whole household and everything in it are deleted too.
4. Recipes the leaving person created stay in the household's shared recipe book, but no longer show who created them.
5. The household's menus and shopping list are not deleted when one person leaves.
6. The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app. The shopping list is a household item and is not part of it.
7. Before deleting, the app asks the person to confirm by typing their email address. If it does not match, nothing is deleted and an error message is shown.
8. Deletion is permanent and cannot be undone. The app warns about this before the person confirms.
9. A person can request the download at most once per day. A second request on the same day shows a message telling them to try again tomorrow.

## Acceptance criteria

### Happy path

- Given a household member, when they ask to download their data, then they get a file with their profile, the recipes they created and the menus they planned, which they can open and read without the app.
- Given a household with two people, when the partner who is not the owner deletes their data after typing their email correctly, then their personal data is deleted, the recipes they created stay in the shared recipe book without showing a creator, and the menus and shopping list of the household remain.
- Given a household with two people, when the owner deletes their data after typing their email correctly, then the partner becomes the owner of the household and the household's recipes, menus and shopping list remain.
- Given the only person in a household, when they delete their data after typing their email correctly, then their data, the household and everything in it are deleted.
- Given a person who is about to delete their data, when they reach the confirmation, then the app warns that deletion is permanent and cannot be undone before they confirm.

### Errors

- Given a person who is about to delete their data, when the email they type does not match their own email, then nothing is deleted and an error message is shown.
- Given a person who already downloaded their data today, when they request the download again on the same day, then no new file is given and a message tells them to try again tomorrow.

### Edge cases

- Given a household where the owner leaves, when the partner stays, then the household is never left without an owner.
- Given a household member, when they try to download or delete another member's data, then they cannot. Each person can act only on their own data.

## Out of scope

- Recovering an account or its data after deletion (deletion is permanent, rule 8).
- Deleting a household while both people stay in it.
- Marked "out of scope for now" by the user in the last round. This story does not define them, and they need their own decision later:
  - whether the menus the leaving person planned stop showing who planned them;
  - whether deletion is immediate or has a waiting period, and any legal or regulatory deadline;
  - whether the download can be requested on its own, and whether the app offers it before deletion;
  - what happens to a pending invitation to a partner (#58) when the owner or the last person leaves.

## Confirmed decisions

- Self-service only; the owner role passes to the partner automatically; the last person deleting removes the household.
- Recipes stay anonymized; menus and shopping list stay.
- The download has profile, recipes created and menus planned, readable without the app. The shopping list is a household item and is not in it.
- Identity check by typing the email address; mismatch means no deletion and an error; deletion is permanent and warned about.
- The download is limited to once per day per person, with a "try again tomorrow" message.
- The benefit is the success statement: take the data away, be sure it is gone, without harming what the other person still uses.
- Out of scope: account recovery after deletion, deleting a household while both people stay, and the four topics listed above.

## Pending proposals

None.

## Open questions

None that block. Non-blocking, to settle during technical planning:

- What counts as "a day" for the download limit (calendar day and its time zone, or 24 hours since the last download) and whether a failed download counts. The user restated the rule without defining it, so planning should pick the simplest reading and show it back for approval.
- Whether the email comparison ignores upper and lower case.
- Whether messages are shown in Spanish, as the epic says the household speaks Spanish.

## Dependencies

- #58 "Invite a partner to the household": defines how a second member joins and the owner role that passes to the partner. Pending invitations are out of scope here.
- #40 "Manage the household shopping list", "Plan the weekly menu" and "Shared recipe book": define the data that is downloaded, kept or deleted.
