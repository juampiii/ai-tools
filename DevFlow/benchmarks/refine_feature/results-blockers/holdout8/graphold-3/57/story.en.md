# Download and delete my data when I leave the app

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a person who is leaving the app, I want to download and delete my own data, so that I can take my data with me and be sure it is gone from the app, without harming what the other person in my household still uses.

## Context and problem
Work item #57 belongs to epic #33, "Shared household meal planning and shopping". Two people (the owner and their partner) share one household. They keep recipes, plan the week's menu and obtain a shopping list from it. A person who leaves the app needs to be able to take their data with them and be sure it is gone from the app. This must not break what the other person still uses.

## Business rules
- Only the person who is leaving can download or delete their own data. Nobody else in the household can do it for them.
- The download contains the person's profile, the recipes they created and the menus they planned. It comes in a file a person can open and read without the app.
- A person can request the download at most once per day.
- Before deleting, the app warns the person that the deletion is permanent and cannot be undone. There is no waiting period to change their mind.
- Before deleting, the app asks the person to confirm by typing their email address.
- Recipes the leaving person created stay in the shared recipe book for the household, but they no longer show who created them.
- The household's menus and shopping list are not deleted when one person leaves. This includes the menus the leaving person planned, which stay in the household for the other person.
- If the owner leaves and the partner stays, the partner automatically becomes the owner of the household.
- If the last person in the household deletes their data, the whole household and everything in it are deleted too.
- The person who stays is told that the other person has left the household the next time they open the app.

## Acceptance criteria
### Happy path
- Given a person who wants to leave the app, when they request the download for the first time that day, then they receive a file with their profile, the recipes they created and the menus they planned, which they can open and read without the app.
- Given a person who has been warned that deletion is permanent and irreversible, when they type their own email address to confirm, then their data is permanently deleted.
- Given a household with two people where one deletes their data, when the deletion finishes, then the household's menus and shopping list remain for the other person.
- Given a person who deletes their data, when the deletion finishes, then the recipes they created stay in the shared recipe book and no longer show who created them.
- Given the owner of a household with a partner, when the owner deletes their data, then the partner automatically becomes the owner of the household.
- Given a person who stays in the household after the other has left, when they next open the app, then they are told the other person has left the household.
- Given the last person in a household, when they delete their data, then the whole household and everything in it are deleted too.

### Errors
- Given a person who has already requested the download today, when they request it a second time the same day, then a message tells them to try again tomorrow.
- Given a person who is about to delete their data, when the email address they type does not match, then nothing is deleted and an error message is shown.
- Given a person in a household, when someone else in the household tries to download or delete that person's data, then it is not allowed.

### Edge cases
- Given a household with two people, when one person deletes their data, then the other person's data, access and the household remain intact.

## Out of scope
- What the person sees if the download or deletion fails or cannot be completed, and what confirmation they see when the deletion finishes successfully.
- What happens if the download is empty because the person created no recipes or menus.
- What happens if both people ask to delete their data at the same time.
- Deleting a household while both people stay.
- Recovering an account after deletion.

## Confirmed decisions
- Only the person who is leaving can download or delete their own data; nobody else in the household can do it for them.
- The household's menus and shopping list are not deleted when one person leaves.
- If the owner leaves and the partner stays, the partner automatically becomes the owner of the household.
- If the last person in the household deletes their data, the whole household and everything in it are deleted too.
- The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app.
- Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them.
- Success is: a person who leaves can take their data with them and be sure it is gone from the app, without harming what the other person still uses.
- Deleting a household while both people stay, and recovering an account after deletion, are out of scope for this story.
- Before deleting, the app asks the person to confirm by typing their email address; if it does not match, nothing is deleted and an error message is shown.
- The deletion is permanent and cannot be undone (no waiting period to change their mind); the app warns about this before the person confirms.
- A person can request the download at most once per day; if they request a second one the same day, a message tells them to try again tomorrow.
- The person who stays is told that the other person has left the household the next time they open the app.
- The menus the person planned are included in their download and stay in the household for the other person.
