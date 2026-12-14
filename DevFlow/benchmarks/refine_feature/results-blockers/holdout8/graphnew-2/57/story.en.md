# Download and delete my data when I leave the app

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a person in a shared household who is leaving the app, I want to download my data and delete it from the app, so that I can take my data with me and be sure it is gone from the app, without harming what the other person still uses.

## Context and problem
This story belongs to epic #33, "Shared household meal planning and shopping". In that epic, two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. A person who leaves the app needs to take their data with them and be sure it is gone. The other person in the household must keep what they still use.

## Business rules
- Only the person who is leaving can download or delete their own data. Nobody else in the household can do it for them.
- The download contains the person's profile, the recipes they created and the menus they planned. It is a file a person can open and read without the app.
- A person can request the download at most once per day.
- Deletion is permanent and cannot be undone. The app warns about this before the person confirms.
- The household's menus and shopping list are not deleted when one person leaves.
- Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them.
- If the owner leaves and the partner stays, the partner automatically becomes the owner of the household.
- If the last person in the household deletes their data, the whole household and everything in it are deleted too.

## Acceptance criteria
### Happy path
- Given a person who is leaving the app and has not requested a download today, when they request the download, then they get a file containing their profile, the recipes they created and the menus they planned, which they can open and read without the app.
- Given a person who is leaving the app, when they start the deletion, then the app warns them that deletion is permanent and cannot be undone before they confirm.
- Given a person who has confirmed the deletion and whose partner stays in the household, when the deletion finishes, then their data is gone from the app and the household's menus and shopping list are still there for the partner.
- Given a person who created recipes in the shared recipe book and has deleted their data, when the partner opens the recipe book, then those recipes are still there and no longer show who created them.
- Given the owner of a household whose partner stays, when the owner deletes their data, then the partner automatically becomes the owner of the household.

### Errors
- Given a person who has already requested the download today, when they request it again on the same day, then they see a message telling them to try again tomorrow and no new download is provided.

### Edge cases
- Given a household with two people, when one of them tries to download or delete the other person's data, then this is not possible. Only the person who is leaving can do it for their own data.
- Given a household where the last remaining person deletes their data, when the deletion finishes, then the whole household and everything in it (recipes, menus and shopping list) are deleted too.

## Out of scope
- Deleting a household while both people stay.
- Recovering an account after deletion.

## Confirmed decisions
- Only the person who is leaving can download or delete their own data. Nobody else in the household can do it for them.
- The household's menus and shopping list are not deleted when one person leaves. If the owner leaves and the partner stays, the partner automatically becomes the owner of the household. If the last person in the household deletes their data, the whole household and everything in it are deleted too.
- The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app. Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them.
- Success is: a person who leaves can take their data with them and be sure it is gone from the app, without harming what the other person still uses.
- Deletion is permanent and cannot be undone. The app warns about this before the person confirms.
- A person can request the download at most once per day. A second request on the same day shows a message telling them to try again tomorrow.
- Deleting a household while both people stay, and recovering an account after deletion, are out of scope for this story.

## Open questions
These questions do not block the story.
- If the download or the deletion fails because of a problem (not because of the daily limit), what should the person see and what should happen to their data? Does everything stay as it was, and can they retry?
- If the household has a pending invitation to another person when the last person deletes their data (or when the owner leaves), what should happen to that invitation?
