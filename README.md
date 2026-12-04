# Job Search Partner

**English** · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

> **Pilot version.** This kit is being tested with its first users. It works, but expect rough edges. Feedback is welcome through the Issues tab.

Job Search Partner turns Claude into a personal job search partner. It interviews you, improves your CV, finds jobs that fit what you actually want, ranks them, emails you the best ones every morning, and helps you apply and prepare for interviews.

You do not need to be technical. Claude asks before anything is sent, applied for or paid for.

It works in English, Spanish and Brazilian Portuguese, with ready-made knowledge of job markets in the **United Kingdom, Portugal, Spain and Brazil**. For any other country, it researches the local market during set-up.

## How it works

```mermaid
flowchart TD
    A[You open the folder in Claude] --> B[Interview: what you want, where, how much]
    B --> C[Discreet or open search]
    C --> D[CV review and improved CV]
    D --> E{Switch on the daily Engine?}
    E -- Not now --> F[Coach: search when you ask]
    E -- Yes --> G[Job alerts into a Job Alerts label]
    G --> H[Every morning: alerts + web search + employer pages]
    H --> I[Fixed scoring rules: blocklist, deal-breakers, dislikes, your priorities]
    I --> J[Report emailed to you: best matches, salary, journey link]
    J --> K[Reply: investigate 3 7]
    K --> L[Closer look: full advert, employer check]
    F --> M[Help to apply: tailored CV, letter, form filled up to Submit]
    L --> M
    M --> N[Tracker and mailbox watching]
    N --> O[Interview prep and mock interview]
    O --> P[Weekly review and tuning]
    P --> Q[Job accepted: clean shutdown]
```

## Two ways to use it

| | **Coach** | **Engine** |
|---|---|---|
| Set-up | None | About 15 minutes, after your CV is ready |
| What you get | Interview, CV review, searches when you ask, help applying, interview prep | Everything in Coach, plus a search every morning, ranked and emailed to your phone, and your application mail tracked for you |
| Needs | Claude | Claude, Python (Claude can install it), Gmail or Microsoft 365 connected to Claude |

Everyone starts with Coach. You can switch the Engine on at any time.

## What you need

- A **paid Claude plan** (Claude Code is not part of the free plan).
- The **Claude desktop app** for Windows or Mac.
- **Your own computer.** Never use a work laptop, work email or work network for a job search: employers can usually see what happens on their devices.
- For the Engine: a computer that is on most mornings, with the Claude app open. If a morning is missed, the next run catches up and tells you.

Daily runs use part of your Claude plan's allowance.

## Getting started

Follow [START-HERE.md](START-HERE.md). In short: download this folder, open it in the Claude app's Code tab, and type **start**.

## What it will never do

- Apply, send a message, post, sign up or pay without your clear yes. The only thing it sends on its own is your daily report, to your own email address.
- Click Submit on an application. It can fill a form for you, then stops so you can check it and submit it yourself.
- Ask for your passwords, or store identity numbers or bank details.
- Open LinkedIn in a browser or scrape any job site. LinkedIn jobs come in through LinkedIn's own job alert emails, so your account is never at risk.
- Invent experience or numbers for your CV.
- Show you jobs from employers or recruiters on your blocklist.

## Your privacy

Everything about you (profile, CV, address, tracker, reports) stays in the `my/` folder on your computer. That folder is never uploaded to this project. Claude processes your information to do the work, under your own Claude account and its terms. See [docs/privacy.md](docs/privacy.md).

When your search ends, the kit walks you through switching everything off and deleting your data.

## What is in this folder

| Path | What it is |
|---|---|
| `START-HERE.md` | How to begin |
| `CLAUDE.md` | Instructions Claude follows in this folder |
| `AGENTS.md` | The same, for other AI coding tools such as Codex (Coach mode only) |
| `phases/` | Step-by-step playbooks for each stage |
| `countries/` | Job boards, CV conventions, contracts and pay for each country |
| `template/` | Starting files copied into `my/` at set-up |
| `scripts/jobsearch.py` | The scoring and report script |
| `docs/` | Privacy and maintainer notes |
| `my/` | Created at set-up. Your files. Never shared. |

## Using it with other AI tools

The playbooks are plain text, so Coach mode also works in OpenAI Codex and other tools that read `AGENTS.md`. The Engine relies on Claude's scheduled tasks and mail connectors, so it needs Claude.

## Contributing

Country files are the easiest place to help: if you know a job market well, corrections and new countries are very welcome. Please never include anyone's personal details in an issue or pull request.

## Licence

MIT. See [LICENSE](LICENSE).
