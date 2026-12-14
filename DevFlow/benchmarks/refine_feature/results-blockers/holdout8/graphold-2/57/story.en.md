# Download and delete my data when I leave the app

**Work item:** #57
**Status:** Ready for technical planning

## User story
As a person in a shared household who is leaving the app, I want to download my data and permanently delete it, so that I can take my data with me and be sure it is gone from the app, without harming what the other person still uses.

## Context and problem
Work item #57 has only a title and no description. It belongs to epic #33, "Shared household meal planning and shopping". In that epic, two people (the owner and their partner) share one household and speak Spanish. They keep recipes, plan the week's menu and get a shopping list from it. The list is used on a phone in the supermarket.

A person who leaves the app needs a way to take their data with them and to be sure it is gone. Much of the content is shared with their partner, so leaving must not damage what the partner still uses.

## Business rules
- Only the person who is leaving can download or delete their own data. Nobody else in the household can do it for them.
- The download contains the person's profile, the recipes they created and the menus they planned. It is in a file a person can open and read without the app.
- A person can request the download at most once per day.
- Before deletion, the app warns that deletion is permanent and cannot be undone.
- To confirm deletion, the person must type their email address.
- Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them.
- The household's menus and shopping list are not deleted when one person leaves.
- If the owner leaves and the partner stays, the partner automatically becomes the owner of the household.
- The remaining person is told that the other person has left the household the next time they open the app.
- If the last person in the household deletes their data, the whole household and everything in it are deleted too.

## Acceptance criteria
### Happy path
- Given a person who has not requested a download today, when they request to download their data, then they get a file with their profile, the recipes they created and the menus they planned, which they can open and read without the app.
- Given a person who wants to delete their data, when they start the deletion, then the app warns them that deletion is permanent and cannot be undone before they confirm.
- Given a person who has seen the warning, when they type their email address correctly and confirm, then their data is permanently deleted.
- Given a household with two people, when one of them deletes their data, then the recipes they created stay in the shared recipe book without showing who created them, and the household's menus and shopping list are kept.
- Given a household where the owner and the partner are both present, when the owner deletes their data, then the partner automatically becomes the owner of the household.
- Given a person whose partner has left the household, when they next open the app, then they are told that the other person has left the household.
- Given a household with only one person left, when that person deletes their data, then the whole household and everything in it are deleted.

### Errors
- Given a person who confirms deletion, when the email address they typed does not match their email address, then nothing is deleted and an error message is shown.
- Given a person who has already requested a download today, when they request it again on the same day, then a message tells them to try again tomorrow.

### Edge cases
- Given a recipe created by the person who left, when anyone in the household views it in the shared recipe book, then it is still available and shows no creator.

## Out of scope
- Deleting a household while both people stay.
- Recovering an account after deletion.
- What "leaving the app" means: deleting the account completely, leaving the shared household while keeping the account, or both.
- What happens to a pending partner invitation (#58) when the last person deletes their data.
- What the person sees if the download or deletion cannot be completed, for example because of a failure midway, and whether anything is deleted if the download fails.
- Whether a person can delete their data without having downloaded a copy first, whether the app requires or recommends downloading first, and what the person sees right after deleting.
- What happens if both people ask to delete their data at the same time, or if one asks for the download while their partner is deleting the household.

## Confirmed decisions
- Only the person who is leaving can download or delete their own data; nobody else in the household can do it for them.
- The download contains the person's profile, the recipes they created and the menus they planned, in a file a person can open and read without the app.
- Recipes the leaving person created stay in the shared recipe book for the household, but no longer show who created them.
- The household's menus and shopping list are not deleted when one person leaves.
- If the last person in the household deletes their data, the whole household and everything in it are deleted too.
- Success is: a person who leaves can take their data with them and be sure it is gone from the app, without harming what the other person still uses.
- Deleting a household while both people stay, and recovering an account after deletion, are out of scope for this story.
- Before deletion, the app asks the person to confirm by typing their email address; if it does not match, nothing is deleted and an error message is shown.
- Deletion is permanent and cannot be undone; the app warns about this before the person confirms.
- A person can request the download at most once per day; a second request on the same day shows a message telling them to try again tomorrow.
- If the owner leaves and the partner stays, the partner automatically becomes the owner of the household.
- The remaining person is told that the other person has left the household the next time they open the app.
