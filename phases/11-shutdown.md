# Phase 11: Shutdown

When the search ends (job accepted, or the person wants to stop), close everything cleanly. Go through the list one step at a time, and do each step only with the person's yes.

1. **Scheduled task:** delete the "Job Search Partner, daily run" task, or guide them to delete it in the Claude app.
2. **Mail:** guide them to delete the Job Alerts filter, then the label or folder, and to switch off the alerts on each board in the "Sources" list (LinkedIn included).
3. **Job boards:** if they posted their CV on boards, guide them to hide or delete it, and to close accounts they no longer want.
4. **LinkedIn:** if they turned on Open to Work, remind them to turn it off.
5. **Keys:** if `my/.env` exists, tell them which services any key there belongs to and where to revoke it. Never read the keys aloud.
6. **Keep what matters:** offer to copy the final CVs, the tracker and the interview notes to a folder they choose.
7. **Delete the rest:** with their yes, delete the `my/` folder. Explain that this removes their profile, address, application pack and all reports from this computer.
8. **Last line:** congratulate them if they got the job, and remind them the kit can be used again any time by running the start prompt.
