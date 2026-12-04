# Phase 6: Build and switch on the Engine

Goal: a daily scheduled run that works without the person, tested end to end, with the first report in their inbox before it is switched on.

## 1. Check the pieces

From the capability check in `phases/00-start.md`, confirm:

- Python works (`python scripts/jobsearch.py selftest` passes).
- Mail tools are connected (Gmail or Microsoft 365), so you can read the Job Alerts label and send or draft the report.
- You can create scheduled tasks.

If mail tools are missing, the report falls back to `my/reports/` plus a notification if one is available. Tell the person what that means: they will need to open the folder to read it.

## 2. Decide the details with the person

- Time of the run (suggest 07:30 local time) and whether they also want an afternoon run.
- The address the report goes to (their personal address).
- Whether they want a short "nothing new today" note on quiet days. Default: no, because the weekly summary proves the system is alive.

Record these in `my/profile.md`, section "Engine".

## 3. Do a test run by hand

Follow `phases/07-daily-run.md` once, in this conversation, with the person watching. Send the report to their address. Ask them to open it on their phone and check that:

- the layout reads well,
- the "Advert" and "Journey" links open,
- the jobs make sense.

Adjust scoring or sources until they are happy.

## 4. Create the scheduled task

Create a daily scheduled task with:

- **Name:** Job Search Partner, daily run
- **Folder:** this folder
- **Time:** as agreed
- **Prompt:** "Run today's job search. Follow phases/07-daily-run.md exactly."

If you cannot create the task yourself, guide the person to create it in the Claude app with the same details.

Explain the limits in plain words:

- The task runs only while the computer is on and the Claude app is open. A missed morning is caught up next time, and the system tells them when runs were missed.
- The first scheduled runs may ask for permission to use some tools. Ask the person to allow them for this folder, so later runs can complete on their own.
- Each run uses part of their Claude plan's allowance.

## 5. Confirm

Log the set-up in `my/notes.md` and tell the person:

- when the first automatic report will arrive,
- how to ask for more detail: reply to the report with "investigate" and the job numbers, or say it here,
- how to pause it: say "pause the daily search".
