# Download and delete my data when I leave the app

**Work item:** #57
**Status:** Needs refinement

## User story
As a person leaving the app, I want to download my data and delete it from the app, so that I can take it with me and be sure it is gone, without harming what the other person in my household keeps using.

## Context and problem
Work item #57 belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household and keep recipes, plan the weekly menu and get a shopping list from it. When one of them leaves the app, they need to be able to take their data and be sure it has disappeared from the app, without affecting the person who stays.

## Business rules
- Only the person who is leaving can download or delete their own data. No one else in the household can do it for them.
- The download contains the person's profile, the recipes they created and the menus they planned, in a file that can be opened and read without the app.
- A person can request the download at most once per day.
- Before deletion, the app asks the person to confirm by typing their email address.
- Deletion is permanent and irreversible, and the app warns about this before the person confirms.
- Recipes created by the person who leaves stay in the household's shared recipe book, but no longer show who created them.
- The household's menus and shopping list are not deleted when a person leaves.
- If the owner of the household leaves and their partner stays, the partner automatically becomes the owner of the household.

## Acceptance criteria
### Happy path
- Given a person who is leaving the app, when they request the download of their data, then they get a file with their profile, the recipes they created and the menus they planned, which they can open and read without the app.
- Given a person who is leaving the app, when they confirm deletion by typing their email address correctly, then their data is deleted permanently from the app.
- Given a person has deleted their data, when the other person in the household uses the app, then the recipes the leaver created are still in the shared recipe book without showing who created them, and the household's menus and shopping list are still there.
- Given the owner of the household leaves and their partner stays, when the owner's data is deleted, then the partner becomes the owner of the household automatically.

### Errors
- Given a person who has already downloaded their data today, when they request the download a second time the same day, then the app shows a message telling them to try again tomorrow.
- Given a person who is about to delete their data, when the email address they type does not match, then nothing is deleted and an error message is shown.

### Edge cases
- Given a person who is not the one leaving, when they try to download or delete another person's data, then the app does not allow it.

## Out of scope
- Deleting a household while both people are still in it.
- Recovering an account after it has been deleted.
- What exactly happens to the account and household membership on deletion (whether the account is removed, the person leaves the household and their session is closed, and whether deletion is immediate or after a delay).
- The journey of the person leaving: where they start the download and deletion from, and whether downloading before deleting is offered or mandatory.

## Confirmed decisions
- Only the person who is leaving can download or delete their own data; no one else in the household can do it for them.
- The download contains the person's profile, the recipes they created and the menus they planned, in a file that can be opened and read without the app.
- The recipes created by the person who leaves stay in the household's shared recipe book, but no longer show who created them.
- The household's menus and shopping list are not deleted when a person leaves.
- Success means that the person who leaves can take their data and be sure it has disappeared from the app, without harming what the other person keeps using.
- Before deletion, the app asks for confirmation by typing the email address; if it does not match, nothing is deleted and an error message is shown.
- Deletion is permanent and irreversible, and the app warns about it before the person confirms.
- If the owner of the household leaves and their partner stays, the partner automatically becomes the owner of the household.
- A person can request the download at most once per day; a second request on the same day shows a message telling them to try again tomorrow.

## Open questions
- The menus planned by the person who leaves stay in the household. Do they keep showing who planned them, or do they stop showing their authorship, as happens with recipes?
- When their data is deleted, is the personal profile of the person who leaves (name and email address) removed from the app, so that no one in the household can see it again?
