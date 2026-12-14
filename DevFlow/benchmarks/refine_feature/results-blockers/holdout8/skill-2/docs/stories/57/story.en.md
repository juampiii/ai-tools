# Download and delete my data when I leave the app

**Work item:** #57 (no link available; no tracker access in this run)
**Status:** Needs refinement

## User story

As a member of a household (the owner or their partner), I want to download and delete my data when I leave the app, so that I can keep what I created and be sure my personal data does not remain.

## Context and problem

- From the work item #57: only the title is available ("Download and delete my data when I leave the app"). There is no description or acceptance criteria.
- From the parent epic #33, "Shared household meal planning and shopping": two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and obtain a shopping list from it. The list is used on a phone in the supermarket. Recipe ingredients have a name, an optional quantity and an optional unit (a line like "sal al gusto" has no number).
- Sibling items, by title only: #40 "Manage the household shopping list"; "Plan the weekly menu"; "Shared recipe book"; #58 "Invite a partner to the household".
- Problem to solve: a person who stops using the app has no way to take their data with them or to have it removed, and much of the content is shared with their household.

## Business rules

1. Any member of the household can download and delete their own data. Only the person leaving can do it; nobody else in the household can do it for them.
2. The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app. It does not include the shopping list.
3. A person can request the download at most once per day. A second request on the same day shows a message telling them to try again tomorrow.
4. When a person deletes their data:
   - Their profile is deleted.
   - The recipes they created stay in the household's shared recipe book, but no longer show who created them.
   - The household's menus and shopping list are not deleted.
5. If the owner leaves and a partner remains in the household, the partner keeps the shared content and becomes the owner.
6. The remaining person is told, the next time they open the app, that the other person has left the household.
7. If the last person in the household deletes their data, the whole household and everything in it are deleted.
8. To delete, the person must confirm by typing their email address. The app warns, before the person confirms, that deletion is permanent and cannot be undone. There is no waiting period and no undo.

## Acceptance criteria

*(Drafted from confirmed rules only. They will be completed when the open questions are answered.)*

### Happy path

- Given a person who belongs to a household, when they request their download, then they get a file they can open and read without the app, containing their profile, the recipes they created and the menus they planned, and no shopping list.
- Given a person who belongs to a household with a partner, when they read the warning, type their own email address and confirm deletion, then their profile is deleted and it cannot be recovered.
- Given the same situation, then the recipes they created remain in the shared recipe book without showing who created them, and the household's menus and shopping list are still there for the partner.
- Given the same situation, when the partner next opens the app, then they are told that the other person has left the household.
- Given the owner of a household with a partner, when the owner deletes their data, then the partner keeps the shared content and becomes the owner.
- Given the last person in a household, when they delete their data, then the household and all its content are deleted.

### Errors

- Given a person who is deleting their data, when the email address they type does not match their own, then nothing is deleted and an error message is shown.
- Given a person who already downloaded their data today, when they request the download again the same day, then no new file is produced and a message tells them to try again tomorrow.

### Edge cases

*(None confirmed yet. See open questions.)*

## Out of scope

- Any legal or business deadline for delivering the download or completing the deletion. (Round 1.)
- Offering or requiring the download on the deletion screen before deleting. (Round 2: "out of scope for now".)
- How upper and lower case are treated when comparing the typed email with the person's email. (Round 2: "out of scope for now".)
- What the person experiences right after deleting, such as being signed out or unable to sign in again. (Round 3: "out of scope for now".)
- Whether the menus the person planned keep or lose their author when the person leaves. They stay in the household's menus (confirmed); what they show about the author is not defined. (Round 4: "out of scope for now".)

## Confirmed decisions

- Any household member (owner or partner) can leave and ask for their own data. (Round 1.)
- The download contains the profile, the recipes the person created and the menus they planned, as a file readable without the app. Shopping lists and household information are not part of it. (Round 1.)
- Recipes created by the person stay in the shared recipe book without showing their author. Household menus and the shopping list are not deleted when one person leaves. (Rounds 1 and 2.)
- When the last person in the household deletes their data, the whole household and its content are deleted. (Round 1.)
- If the owner leaves and a partner remains, the partner keeps the shared content and becomes the owner. (Round 1.)
- Deletion requires typing the person's email address; a mismatch deletes nothing and shows an error. Deletion is permanent, with a warning beforehand. (Round 1.)
- Only the person leaving can download or delete their own data. (Round 2.)
- The download can be requested at most once per day; a second request the same day shows a "try again tomorrow" message. (Round 2.) From this, the download is a request the person can make on its own; it does not have to be tied to deleting.
- The remaining person is told, on their next opening of the app, that the other person has left the household. (Round 2.)

## Pending proposals

The user paused the refinement here. Stopping confirms nothing, so the proposal below stays pending.

Round 5 (pending confirmation; an "ok" confirms only this):

1. **"Once per day":** it means once per calendar day, counted in the time of the person making the request. *(Blocking: it defines when the second request is refused.)*

## Open questions

- What does "once per day" mean exactly: a calendar day or 24 hours from the last download? The replies of rounds 3 and 4 repeated the rule without defining the day. Proposed in round 5, proposal 1. *(Blocks closing, because it changes when the second request is refused. It is the only blocker left.)*

## Dependencies

- #58 "Invite a partner to the household": it defines how a partner joins, which affects what happens when a member leaves. *(To confirm; from the sibling title only.)*
- #40 "Manage the household shopping list", "Plan the weekly menu" and "Shared recipe book": they produce the data that is downloaded, kept or deleted. *(To confirm; from sibling titles only.)*
