# Download and delete my data when I leave the app

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a person who shares a household in the app, I want to download my data and then permanently delete it when I leave, so that I can take my data with me and be certain it has disappeared from the app, without harming what the other person in the household keeps using.

## Context and problem
This work item is part of epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. A person who wants to stop using the app needs to take their data with them and know it has been removed. This must not damage the shared household that the other person continues to use.

## Business rules
- Only the person who is leaving can download and delete their own data. No one else in the household can do it on their behalf.
- "Leaving the app" means leaving the shared household and deleting the personal data of the account.
- The person's data consists of their profile, the recipes they created and the menus they planned.
- The download is delivered as a file that can be opened and read without the app. It contains the person's profile, recipes and menus.
- Before deleting, the app asks the person to confirm by typing their email address. If it does not match, nothing is deleted and an error message is shown.
- Deletion is permanent and irreversible. The app warns the person of this before they confirm.
- If the household owner leaves and the partner stays, the partner automatically becomes the household owner.
- If the last person in the household deletes their data, the whole household and everything it contains are also deleted.
- The person who stays receives a notice that the other person has left the household the next time they open the app.
- Recipes created by the person who leaves remain in the household's shared recipe book, but no longer show who created them.
- The household's menus and shopping list are not deleted when one person leaves.

## Acceptance criteria
### Happy path
- Given a person who wants to leave the app, when they download their data, then they receive a file that can be opened and read without the app and contains their profile, their recipes and their menus.
- Given a person who has started the deletion, when the app asks for confirmation, then it warns them that the deletion is permanent and irreversible.
- Given a person who has seen the warning, when they type their own email address correctly and confirm, then they leave the shared household and their personal data is deleted.
- Given a person who has left, when the other person next opens the app, then the other person sees a notice that the first person has left the household.
- Given a person who created recipes and then left, when the remaining person views the shared recipe book, then those recipes are still there and do not show who created them.
- Given a person who left, when the remaining person views the household's menus and shopping list, then these have not been deleted.

### Errors
- Given a person who is asked to confirm deletion, when the email address they type does not match, then nothing is deleted and an error message is shown.
- Given a person other than the one leaving, when they try to download or delete that person's data, then this is not allowed, because only the person who is leaving can do it.

### Edge cases
- Given a household owner who leaves while their partner stays, when the deletion is completed, then the partner automatically becomes the household owner.
- Given the last person in the household, when they delete their data, then the whole household and everything it contains are also deleted.

## Out of scope
- Deleting a household while both people are still in it.
- Recovering an account after it has been deleted.

## Confirmed decisions
- Who can download and delete their data when leaving the app: only the person who is leaving can download and delete their own data; no one else in the household can do it on their behalf.
- What "leaving the app" means: leaving the app means leaving the shared household and deleting the personal data of the account. If the owner leaves and the partner stays, the partner automatically becomes the household owner. If the last person in the household deletes their data, the whole household and everything it contains are also deleted. The person who stays receives a notice that the other has left the household the next time they open the app.
- Which data counts as "my data": the data is the person's profile, the recipes they created and the menus they planned. The download is delivered as a file that can be opened and read without the app. Recipes created by the person who leaves remain in the household's shared recipe book, but no longer show who created them. The household's menus and shopping list are not deleted when a person leaves.
- The benefit the user is looking for: to take their data with them and to be certain it has disappeared from the app, without harming what the other person continues to use.
- How the user will know it worked: the person receives a downloadable file, readable without the app, with their profile, recipes and menus. Before deleting, the app asks them to confirm by typing their email address; if it does not match, nothing is deleted and an error message is shown. Deletion is permanent and irreversible, and the app warns of this before the person confirms.
- Scope of the story: the story includes both the download and the deletion of the data of the person who leaves. Out of scope are deleting a household while both people are still in it and recovering an account after it has been deleted.

## Open questions
These questions do not block the story.
- If the download or the deletion fails because of an unexpected problem, what should the person see, and is their account kept intact so they can try again?
- What should happen if both people in the household decide to leave at the same time, or if a person deletes their data without having downloaded the file first?
