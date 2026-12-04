# Phase 7: The daily run

This is what every scheduled run does, in order. It also serves for a search on request in Coach mode (skip the email steps and show the result in the chat).

If any step fails, go to "When something breaks" at the end. Never stop silently.

## Step 1. Read the person's files

Read `my/profile.md`, `my/scoring-rules.json` and `my/notes.md`. Run:

```
python scripts/jobsearch.py health
```

## Step 2. Pick up requests and replies

Using the mail tools, look at the person's inbox for the last two days:

1. **Replies to the report** that ask to investigate jobs, for example "investigate 3 and 7" (in any language). For each, run `python scripts/jobsearch.py investigate 3 7`. It records the request and prints the jobs.
2. **Application mail** from employers, recruiters and job boards: acknowledgements, recruiter approaches, interview invitations, rejections. Update `my/tracker.csv` for each one (stage, contact, next step, follow-up date). Draft a reply where one is needed, as a draft only. Never send.

Read only mail that is about the job search. Ignore everything else in the inbox.

## Step 3. Investigate what was asked for

For each job the person asked to investigate:

- Find the original advert. If it came from LinkedIn, look for the same job on the employer's own site with web search; never open LinkedIn. If it exists only on LinkedIn, say so and leave it to the person.
- Read that single page: full description, closing date, how to apply.
- Check the employer: what it does, size, recent news, whether it is growing or cutting jobs.
- Add the findings to the tracker row and to the report under "Investigated".

## Step 4. Collect new jobs

1. Read the **Job Alerts** label or folder for alerts received since the last successful run. Extract each job: title, employer, location, link, salary if shown.
2. Run a few **targeted web searches** for each source in the profile's "Sources" section, for the target roles and areas. Prefer listings from the last 72 hours. Ignore anything older than 30 days.
3. Check the public careers pages of target employers, once each.

Do not open individual listings in bulk. The alert or search result is enough for a first score.

## Step 5. Write the jobs file

Write all jobs found to `my/data/incoming.json` as a list. Each job:

```json
{
  "title": "Office Manager",
  "employer": "Example Ltd",
  "recruiter": "",
  "location": "Town, Area",
  "url": "https://...",
  "source": "Indeed alert",
  "salary_text": "30,000 to 34,000 a year",
  "salary_min": 30000,
  "salary_max": 34000,
  "salary_estimated": false,
  "work_mode": "hybrid",
  "office_days": 3,
  "contract": "permanent",
  "posted": "2026-12-03",
  "closing_date": "",
  "apply_method": "Employer website",
  "summary": "Short description, first 300 characters or so",
  "role_fit": "good",
  "seniority": "match",
  "why": "One line in the report language",
  "ratings": {"company_reputation": 0.7}
}
```

- Salary in the same unit as `my/scoring-rules.json`. If no salary is shown, estimate a range from current local data, set `salary_estimated` to true, and say where the estimate came from in `salary_text`.
- `work_mode` is `remote`, `hybrid`, `office` or `unknown`.
- Leave a field empty rather than guess.

## Step 6. Add the extras, score and render

If you have anything besides new jobs, write it to `my/data/report-extras.json` (in the report language):

```json
{
  "mail": [{"text": "Interview invitation from Example Ltd, Tuesday 10:00. Say 'prepare me' to start the prep pack."}],
  "investigated": [{"title": "Office Manager", "employer": "Example Ltd", "url": "https://...", "findings": "Closes 15 Dec. Apply on the employer's site. Growing team, good reviews. Journey about 35 minutes."}],
  "weekly": "Five to eight lines from phases/10-weekly-review.md, on the weekly review day only"
}
```

Leave out any key with nothing in it. Once a job's findings are in the report, remove it from `my/data/investigate.json`.

Then run:

```
python scripts/jobsearch.py score
python scripts/jobsearch.py report
```

`score` removes blocklisted and deal-breaker jobs, drops jobs already seen, merges duplicates, scores the rest and keeps the best. `report` writes the report to `my/reports/` and prints three lines: `REPORT` (the file), `SUBJECT` (the email subject) and `WORTH_SENDING` (yes or no).

## Step 7. Send

- If `WORTH_SENDING` is yes: send the report HTML to the person's own address with the printed subject line. If the mail tools can only create drafts, create it as a draft in their mailbox and say so in the run log.
- If it is no: send nothing, unless the profile asks for a daily "nothing today" note.
- On the weekly review day (see `phases/10-weekly-review.md`), add the weekly summary.

## Step 8. Log the run

```
python scripts/jobsearch.py log-run ok "12 checked, 3 sent"
```

Use `nothing` instead of `ok` when nothing was sent.

## When something breaks

If any step fails and you cannot fix it safely within the run:

1. Log it: `python scripts/jobsearch.py log-run failed "what failed"`.
2. Send the person a short email with the subject "Job Search Partner: today's run failed", saying what failed in plain words and what they can do (usually: open the folder in the Claude app and say "fix the daily run").
3. If even email fails, write the same message to `my/reports/FAILED-<date>.txt`. The next session will see it through the `health` check.
