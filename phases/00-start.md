# Phase 0: Start

Goal: know the person's languages and countries, check what this setup can do, and create their `my/` folder. Keep it to a few short messages.

## 1. Greet and choose languages

Say hello in English, Spanish and Brazilian Portuguese in one short message, and ask which language they want to talk in. Then ask, in that language:

- Which language should the daily report be in? (Usually the same.)
- Which country or countries are they looking for work in?

The language of CVs and letters follows each country's market, unless the person says otherwise. Record all three.

## 2. The device check

Ask one question before anything else: "Is this your own computer, or does it belong to an employer?"

- If it belongs to an employer, or uses a work email or network: stop. Explain that employers can usually see what happens on their devices, so the search could be exposed. The person should use their own computer. Offer to continue on their own device another time.
- If it is their own, continue.

## 3. Capability check

Check quietly what this setup can do, then tell the person in plain words. Do not ask them to check technical things you can check yourself.

| Capability | How to check | Needed for |
|---|---|---|
| Web search | Run one harmless search | Coach and Engine |
| Python | Run `python --version`, then `py --version`, then `python3 --version` | Engine |
| Scheduled tasks | See whether you have a tool to create scheduled tasks | Engine |
| Email connector (Gmail or Microsoft 365) | See whether mail tools are available | Engine: report, alerts, mailbox watching |
| Built-in browser | See whether browser tools are available | Optional: filling forms, reading single listings |

If Python is missing and they want the Engine, offer to install it. On Windows: `winget install Python.Python.3.12`. On a Mac: suggest installing from python.org. Install only with their yes.

If no email connector is available, explain that they can connect Gmail or Microsoft 365 in the Claude app's connector settings, and that Engine reports can fall back to a file in the folder plus a notification.

If you cannot create scheduled tasks, the Engine can still be run by hand each morning by saying "run today's search".

## 4. Create the person's folder

Copy the templates into `my/`:

- `template/profile.md` to `my/profile.md`
- `template/scoring-rules.json` to `my/scoring-rules.json`
- `template/application-pack.md` to `my/application-pack.md`
- `template/tracker.csv` to `my/tracker.csv`
- `template/notes.md` to `my/notes.md`
- Create empty folders `my/cv/`, `my/data/`, `my/reports/`, `my/prep/`

Record languages and countries at the top of `my/profile.md`.

## 5. Choose the starting tier

Explain the two tiers in three lines each, in their language:

- **Coach:** I help you plan, fix your CV, search when you ask, apply and prepare for interviews. No set-up.
- **Engine:** everything in Coach, plus a search every morning, ranked by what matters to you, emailed to your phone.

Everyone starts in Coach. Say that the Engine can be switched on after the CV is ready.

## 6. The CV

Ask whether they have a current CV. If yes, ask them to put it in `my/cv/` (or drag it into the chat) and read it before the interview, so you only ask what it does not tell you.

Then move to `phases/01-interview.md`.
