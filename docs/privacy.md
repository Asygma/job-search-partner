# Privacy

Job Search Partner is a set of instructions and a small script. It has no server, no account and no database of its own. The people who made it never see your information.

## Where your information lives

| Information | Where |
|---|---|
| Profile, address, CV, application pack, tracker, reports, notes | The `my/` folder on your computer |
| The conversation with Claude, and the files Claude reads | Processed by Anthropic under your own Claude account and its terms and privacy settings |
| Job alert emails and the daily report | Your own mailbox |
| Accounts on job boards and LinkedIn | Those services, under their own terms |

The `my/` folder is excluded from version control, so it is never uploaded to this project, even if you update the kit with git.

## What the kit avoids

- It never stores identity numbers, tax numbers, passport numbers, bank details or passwords.
- It reads only job-related email: alerts, and messages from employers, recruiters and job boards.
- It never contacts an employer or recruiter on your behalf without your yes.
- It never signs in to any website for you, and never opens LinkedIn.

## Your home address

The address is used only to build Google Maps journey links in your report. It sits in `my/` and in the reports emailed to your own address. Clicking a journey link sends the address to Google Maps, as typing it there yourself would. If you prefer, give a nearby street or just your town.

## Other people's information

Referees' details go in the application pack only with their permission. Interview prep may include public information about the people interviewing you; it stays in `my/prep/`.

## Deleting everything

The shutdown step (`phases/11-shutdown.md`) removes the scheduled task, guides you through switching off alerts and board accounts, and deletes the `my/` folder once you have kept what you want. You can also delete the whole Job Search folder at any time.
