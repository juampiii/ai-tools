# Download and delete my data when I leave the app

**Work item:** #57
**Status:** Needs refinement

## User story
As a person in a shared household, I want to download my data and permanently delete it when I leave the app, so that I can take my data with me and be certain it has disappeared from the app, without harming what the other person still uses.

## Context and problem
Two people (the owner and their partner) share one household, keep recipes, plan the weekly menu and obtain a shopping list from it. When one of them leaves the app, they need to be able to take their data and be sure it is gone, while the other person keeps using the shared household. The work item itself has only a title; this story is built from the confirmed decisions.

This story is considered successful when the person who leaves can take their data and be certain it has disappeared from the app, without harming what the other person still uses.

## Business rules
- Only the person who is leaving can download or delete their own data. Nobody else in the household can do it for them.
- The download contains the person's profile, the recipes they created and the menus they planned, in a file that can be opened and read without the app.
- A download can be requested at most once per day.
- Before deletion, the app asks the person to confirm by typing their email address.
- Deletion is permanent and irreversible, and the app warns about this before the person confirms.
- When a person leaves, the household's menus and shopping list are not deleted.
- Recipes created by the person who leaves remain in the household's shared recipe book, but no longer show who created them.
- If the owner leaves and the partner stays, the partner automatically becomes the owner of the household.
- The person who stays receives a notice that the other person has left the household the next time they open the app.
- If the last person in the household deletes their data, the entire household and everything it contains are also deleted. This takes effect when that person's deletion is completed.
- An owner who is alone in the household counts as the last person in the household.

## Acceptance criteria
### Happy path
- Given a person who wants to leave, when they request a download for the first time that day, then they get a file with their profile, the recipes they created and the menus they planned, which can be opened and read without the app.
- Given a person who confirms deletion by typing their email address correctly after the app has warned that it is permanent and irreversible, when the deletion completes, then their data has disappeared from the app.
- Given a household with two people where the owner deletes their data, when the deletion completes, then the partner automatically becomes the owner, and the household's menus and shopping list are kept.
- Given a person who left the household and recipes they created, when the other person opens the shared recipe book, then those recipes are still there and no longer show who created them.
- Given a person who left the household, when the remaining person opens the app next, then they receive a notice that the other person has left the household.
- Given the last person in the household, when their deletion completes, then the entire household and everything it contains are also deleted.
- Given an owner who is alone in the household, when their deletion completes, then the entire household and everything it contains are deleted.

### Errors
- Given a person who has already downloaded their data today, when they request a second download the same day, then a message tells them to try again tomorrow.
- Given a person who is asked to confirm deletion, when the email address they type does not match, then nothing is deleted and an error message is shown.

### Edge cases
- Given a household with two people where the partner (not the owner) deletes their data, when the deletion completes, then the owner stays as owner and the household's menus and shopping list are kept.
- Given another member of the household, when they try to download or delete the data of the person who is leaving, then they cannot do it.

## Out of scope
- Deleting a household while both people are still in it.
- Recovering an account after it has been deleted.
- The journey of the person who leaves: where the option is found, whether download and delete are separate or offered together, and whether downloading is required before deleting.
- What happens to the person's account when they delete their data: session closing, no longer being able to sign in, and whether data disappears immediately or after some time.
- What the person sees if the download fails or the deletion fails halfway, beyond the email mismatch case, including the message and retry option.
- Downloading data and staying in the app without deleting it.
- What happens to the household and the pending invitation if the owner leaves while the partner's invitation is still pending acceptance.
- The order in which requests are handled when both people ask to delete their data at almost the same time, and which of them counts as the last person in the household.

## Confirmed decisions
- Only the person who is leaving can download or delete their own data; nobody else in the household can do it for them.
- The household's menus and shopping list are not deleted when a person leaves.
- If the owner leaves and the partner stays, the partner automatically becomes the owner of the household.
- If the last person in the household deletes their data, the entire household and everything it contains are also deleted.
- The person who stays receives a notice that the other person has left the household the next time they open the app.
- The download contains the person's profile, the recipes they created and the menus they planned, in a file that can be opened and read without the app.
- Recipes created by the person who leaves remain in the household's shared recipe book, but no longer show who created them.
- The benefit sought is that the person who leaves can take their data and be certain it has disappeared from the app, without harming what the other person still uses.
- Before deletion, the app asks the person to confirm by typing their email address; if it does not match, nothing is deleted and an error message is shown.
- Deletion is permanent and irreversible, and the app warns about this before the person confirms.
- Deleting a household while both people are still in it, and recovering an account after its deletion, are out of this story.
- A download can be requested at most once per day; a second request the same day shows a message saying to try again tomorrow.
- When the deletion of the last person in the household is completed, the entire household and everything it contains are also deleted.
- If the owner is alone in the household, they count as the last person in the household, and when their deletion completes the entire household and everything it contains are deleted.

## Open questions
- When a person leaves, the menus they planned and the shopping list items they added are kept, but do they still show their name, or do they become anonymous, like the recipes?
