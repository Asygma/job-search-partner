# Notes for maintainers

## Before every push

This repository is public. It must never contain anyone's personal details: no real job seekers' names, addresses, emails, phone numbers, CVs or employers.

Run the privacy check before every push:

```
python scripts/privacy_check.py
```

It scans every tracked file for email addresses and phone numbers, and for any names you list, one per line, in a local file called `privacy-names.txt` at the repository root. That file is ignored by git, so the names themselves never get published.

Then run the script self-test:

```
python scripts/jobsearch.py selftest
```

## Writing rules

- English in British English, Spanish as used in Spain, Portuguese as used in Brazil (European Portuguese only inside `countries/pt.md` advice).
- No em dashes. No exclamation marks.
- Plain words for non-technical readers. Expand acronyms the first time.

## Changing the kit

- Everything outside `my/` belongs to the kit and is replaced when a person updates. Never ask people to edit kit files; their changes go in `my/`.
- Keep `CLAUDE.md` short. Detail goes in `phases/`, loaded only when needed.
- Hard rules in `CLAUDE.md` may be tightened, never loosened, without a clear reason recorded in the commit message.
- If the job format in `phases/07-daily-run.md` changes, update `scripts/jobsearch.py` and its self-test in the same commit.
