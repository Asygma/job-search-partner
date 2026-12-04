# Phase 5: Scoring

Goal: `my/scoring-rules.json` filled in from the profile, explained to the person in plain words, and adjusted until they agree.

The score is calculated by `scripts/jobsearch.py`, not by you, so the same job always gets the same score. Your part is to give each job a few judgements (below) and the one-line reason it fits.

## How the score works (explain this in plain words)

1. **Blocklist:** any job from an employer or recruiter on the blocklist is removed before anything else and never shown.
2. **Deal-breakers:** any job matching a deal-breaker is dropped.
3. **Score from 0 to 100,** built from the priorities the person ranked. The first priority counts most, the last counts least.
4. **Dislikes:** each one found costs points, and the reason is shown.
5. Only jobs above the minimum score reach the report, best first, ten at most unless they ask for more.

## Filling in `my/scoring-rules.json`

Map the profile into the file. The fields are documented in `template/scoring-rules.json`. Key points:

- `priorities`: the person's ranked list, using these names where they fit: `role_fit`, `salary`, `location`, `seniority`, `remote_days`, `company_reputation`, `growth`, `stability`, `sector`. Any other priority they named can be added with its own name; you then rate it per job.
- `blocklist`: employer and recruiter names, lower case, including group companies.
- `deal_breakers`: words or phrases that drop a job when they appear in the title, contract or description. Keep them specific ("night shifts", "commission only").
- `dislikes`: phrases with the points each costs.
- `acceptable_areas`: towns, districts or postcode areas; `outside_areas` set to `drop` or `penalise`.
- `home_address` and `travel_mode` (`transit`, `driving`, `bicycling` or `walking`): used only to build the journey link.
- `salary`: minimum and target in the country's usual form, and whether a stated salary below the minimum drops the job.

Show the person a plain summary of the rules (not the JSON) and change anything they want.

## Your judgements per job

When you collect jobs, add these fields to each one (see `phases/07-daily-run.md` for the full job format):

- `role_fit`: `strong`, `good`, `partial` or `weak`, comparing the advert with the CV and target roles.
- `seniority`: `match`, `above` or `below` compared with the level they aim for.
- `why`: one line, in the report language, saying why it fits or not.
- `ratings`: a value from 0 to 1 for any other priority they ranked (for example `"company_reputation": 0.8`), only where you have evidence. Leave it out when you do not know.

Then move to `phases/06-engine.md`, or back to Coach if they only wanted searches on request.
