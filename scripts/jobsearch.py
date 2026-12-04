#!/usr/bin/env python3
"""Job Search Partner helper script.

Scores jobs with fixed rules, remembers jobs already seen, renders the
mobile report and keeps the run log. Standard library only.

Commands:
  selftest                  check the script works on this computer
  health                    report missed or failed runs
  score                     score my/data/incoming.json into my/data/shortlist.json
  report                    render my/data/shortlist.json into my/reports/
  investigate N [N ...]     record "investigate" requests by report number or job id
  log-run STATUS [NOTE]     STATUS is ok, nothing or failed
  weekly                    numbers for the weekly review
"""

import csv
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil
import sys
import tempfile
import unicodedata
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

FIT = {"strong": 1.0, "good": 0.75, "partial": 0.4, "weak": 0.1}
SENIORITY = {"match": 1.0, "above": 0.7, "below": 0.2}
SEEN_DAYS = 120

LABELS = {
    "en": {
        "subject": "Job Search Partner: {n} new matches, {d}",
        "subject_none": "Job Search Partner: update, {d}",
        "title": "Your job matches",
        "score": "Score",
        "salary": "Salary",
        "estimate": "estimate",
        "not_stated": "not stated",
        "apply": "How to apply",
        "closes": "Closes",
        "advert": "Advert",
        "journey": "Journey",
        "remote": "Remote",
        "why": "Why",
        "warnings": "Watch out",
        "investigated": "Investigated",
        "mail": "Applications and replies",
        "weekly": "This week",
        "reply": "To look closer, reply with: investigate and the numbers, for example \"investigate 2 5\".",
        "stats": "{checked} jobs checked, {new} new, {shown} shown. Filtered out: {filtered}.",
        "none": "No new strong matches today.",
        "reasons": {"duplicate": "duplicates", "seen_before": "seen before", "blocklist": "blocklist",
                    "deal_breaker": "deal-breakers", "outside_areas": "outside your areas",
                    "below_min_salary": "below minimum salary", "below_seniority": "below your level",
                    "below_min_score": "low score", "over_limit": "over the daily limit"},
        "w_salary_missing": "Salary not stated",
        "w_salary_estimate": "Salary is an estimate",
        "w_below_min": "Below your minimum salary",
        "w_outside": "Outside your areas",
        "w_office_days": "More office days than you want",
        "w_dislike": "Dislike: {p}",
    },
    "es": {
        "subject": "Job Search Partner: {n} ofertas nuevas, {d}",
        "subject_none": "Job Search Partner: novedades, {d}",
        "title": "Tus ofertas",
        "score": "Puntuación",
        "salary": "Salario",
        "estimate": "estimado",
        "not_stated": "no indicado",
        "apply": "Cómo inscribirse",
        "closes": "Cierra",
        "advert": "Oferta",
        "journey": "Trayecto",
        "remote": "Remoto",
        "why": "Por qué",
        "warnings": "Atención",
        "investigated": "Investigadas",
        "mail": "Candidaturas y respuestas",
        "weekly": "Esta semana",
        "reply": "Para ver más, responde con: investigar y los números, por ejemplo \"investigar 2 5\".",
        "stats": "{checked} ofertas revisadas, {new} nuevas, {shown} mostradas. Descartadas: {filtered}.",
        "none": "Hoy no hay ofertas nuevas que encajen bien.",
        "reasons": {"duplicate": "duplicadas", "seen_before": "ya vistas", "blocklist": "lista de exclusión",
                    "deal_breaker": "motivos de descarte", "outside_areas": "fuera de tus zonas",
                    "below_min_salary": "por debajo del salario mínimo", "below_seniority": "por debajo de tu nivel",
                    "below_min_score": "puntuación baja", "over_limit": "por encima del límite diario"},
        "w_salary_missing": "Salario no indicado",
        "w_salary_estimate": "Salario estimado",
        "w_below_min": "Por debajo de tu salario mínimo",
        "w_outside": "Fuera de tus zonas",
        "w_office_days": "Más días de oficina de los que quieres",
        "w_dislike": "No te gusta: {p}",
    },
    "pt-BR": {
        "subject": "Job Search Partner: {n} vagas novas, {d}",
        "subject_none": "Job Search Partner: novidades, {d}",
        "title": "Suas vagas",
        "score": "Pontuação",
        "salary": "Salário",
        "estimate": "estimativa",
        "not_stated": "não informado",
        "apply": "Como se candidatar",
        "closes": "Encerra",
        "advert": "Vaga",
        "journey": "Trajeto",
        "remote": "Remoto",
        "why": "Por quê",
        "warnings": "Atenção",
        "investigated": "Investigadas",
        "mail": "Candidaturas e respostas",
        "weekly": "Esta semana",
        "reply": "Para ver mais, responda com: investigar e os números, por exemplo \"investigar 2 5\".",
        "stats": "{checked} vagas verificadas, {new} novas, {shown} mostradas. Descartadas: {filtered}.",
        "none": "Nenhuma vaga nova com boa compatibilidade hoje.",
        "reasons": {"duplicate": "duplicadas", "seen_before": "já vistas", "blocklist": "lista de bloqueio",
                    "deal_breaker": "critérios eliminatórios", "outside_areas": "fora das suas regiões",
                    "below_min_salary": "abaixo do salário mínimo", "below_seniority": "abaixo do seu nível",
                    "below_min_score": "pontuação baixa", "over_limit": "acima do limite diário"},
        "w_salary_missing": "Salário não informado",
        "w_salary_estimate": "Salário estimado",
        "w_below_min": "Abaixo do seu salário mínimo",
        "w_outside": "Fora das suas regiões",
        "w_office_days": "Mais dias presenciais do que você quer",
        "w_dislike": "Você prefere evitar: {p}",
    },
}


# ---------- helpers ----------

def norm(text):
    text = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def today():
    return dt.date.today()


def job_key(job):
    loc = norm(job.get("location")).split(" ")[0] if job.get("location") else ""
    return f"{norm(job.get('title'))}|{norm(job.get('employer') or job.get('recruiter'))}|{loc}"


def job_id(job):
    return hashlib.sha1(job_key(job).encode()).hexdigest()[:8]


def labels(rules):
    return LABELS.get(rules.get("report_language", "en"), LABELS["en"])


def maps_link(rules, job):
    home = (rules.get("home_address") or "").strip()
    if not home or job.get("work_mode") == "remote" or not job.get("location"):
        return ""
    dest = ", ".join(x for x in [job.get("employer"), job.get("location")] if x)
    q = {"api": "1", "origin": home, "destination": dest,
         "travelmode": rules.get("travel_mode", "transit")}
    return "https://www.google.com/maps/dir/?" + urllib.parse.urlencode(q)


def phrases(items):
    out = []
    for item in items or []:
        if isinstance(item, dict):
            p, pts = norm(item.get("phrase")), item.get("points", 10)
        else:
            p, pts = norm(item), 10
        if p:
            out.append((p, pts))
    return out


def contains(haystack, phrase):
    return f" {phrase} " in f" {haystack} "


# ---------- scoring ----------

def weights(priorities):
    n = len(priorities)
    raw = [n - i for i in range(n)]
    total = sum(raw) or 1
    return {p: 100.0 * r / total for p, r in zip(priorities, raw)}


def score_job(job, rules, lab):
    """Return (score, warnings, drop_reason)."""
    warnings = []
    hay = norm(" ".join(str(job.get(k, "")) for k in ("title", "contract", "summary")))
    hay_all = norm(" ".join(str(job.get(k, "")) for k in ("title", "employer", "contract", "summary", "location")))

    for p, _ in phrases(rules.get("deal_breakers")):
        if contains(hay, p):
            return 0, warnings, "deal_breaker"

    comp = {}
    comp["role_fit"] = FIT.get(job.get("role_fit"), 0.5)

    sen = job.get("seniority")
    if sen == "below" and rules.get("never_below_seniority"):
        return 0, warnings, "below_seniority"
    comp["seniority"] = SENIORITY.get(sen, 0.5)

    # salary
    sal = rules.get("salary", {})
    smin, starget = float(sal.get("min") or 0), float(sal.get("target") or 0)
    top = job.get("salary_max") or job.get("salary_min")
    if not smin and not starget:
        comp["salary"] = 1.0
    elif not top:
        comp["salary"] = 0.5
        warnings.append(lab["w_salary_missing"])
    else:
        top = float(top)
        if job.get("salary_estimated"):
            warnings.append(lab["w_salary_estimate"])
        if smin and top < smin:
            if sal.get("drop_below_min") and not job.get("salary_estimated"):
                return 0, warnings, "below_min_salary"
            comp["salary"] = 0.0
            warnings.append(lab["w_below_min"])
        elif starget > smin and top < starget:
            comp["salary"] = 0.5 + 0.5 * (top - smin) / (starget - smin)
        else:
            comp["salary"] = 1.0

    # location
    mode = job.get("work_mode", "unknown")
    areas = [norm(a) for a in rules.get("acceptable_areas", []) if norm(a)]
    loc = norm(job.get("location"))
    if mode == "remote" and rules.get("remote_ok", True):
        comp["location"] = 1.0
    elif not areas:
        comp["location"] = 1.0
    elif not loc:
        comp["location"] = 0.5
    elif any(contains(loc, a) for a in areas):
        comp["location"] = 1.0
    else:
        if rules.get("outside_areas") == "drop":
            return 0, warnings, "outside_areas"
        comp["location"] = 0.0
        warnings.append(lab["w_outside"])

    # office days
    max_days = int(rules.get("max_office_days", 5))
    days = job.get("office_days")
    if mode == "remote":
        comp["remote_days"] = 1.0
    elif days is None or days == "":
        days = 5 if mode == "office" else None
    if "remote_days" not in comp:
        if days is None:
            comp["remote_days"] = 0.5
        elif int(days) <= max_days:
            comp["remote_days"] = 1.0
        else:
            comp["remote_days"] = max(0.0, 1 - 0.34 * (int(days) - max_days))
            warnings.append(lab["w_office_days"])

    ratings = job.get("ratings") or {}
    total = 0.0
    for name, w in weights(rules.get("priorities", [])).items():
        value = comp.get(name, ratings.get(name, 0.5))
        try:
            value = min(1.0, max(0.0, float(value)))
        except (TypeError, ValueError):
            value = 0.5
        total += w * value

    for p, pts in phrases(rules.get("dislikes")):
        if contains(hay_all, p):
            total -= float(pts)
            warnings.append(lab["w_dislike"].format(p=p))

    return int(round(min(100, max(0, total)))), warnings, None


def blocked(job, rules):
    hay = norm(" ".join(str(job.get(k, "")) for k in ("employer", "recruiter", "url", "summary")))
    return any(contains(hay, b) for b, _ in phrases(rules.get("blocklist")))


def richness(job):
    return sum(1 for v in job.values() if v not in (None, "", [], {}))


def cmd_score(my):
    rules = load_json(my / "scoring-rules.json", None)
    if rules is None:
        sys.exit("my/scoring-rules.json not found. Run the set-up first.")
    lab = labels(rules)
    incoming = load_json(my / "data" / "incoming.json", [])
    seen = load_json(my / "data" / "seen.json", {})
    counts = {k: 0 for k in LABELS["en"]["reasons"]}

    # merge duplicates within today's batch
    merged, by_url = {}, {}
    for job in incoming:
        key = job_key(job)
        url = (job.get("url") or "").split("?")[0]
        if url and url in by_url:
            key = by_url[url]
        if key in merged:
            counts["duplicate"] += 1
            keep = merged[key]
            sources = {s for s in (keep.get("source"), job.get("source")) if s}
            if richness(job) > richness(keep):
                merged[key] = keep = job
            keep["source"] = ", ".join(sorted(sources))
        else:
            merged[key] = job
        if url:
            by_url[url] = key

    stamp = today().isoformat()
    scored = []
    for job in merged.values():
        jid = job_id(job)
        job["id"] = jid
        if jid in seen:
            counts["seen_before"] += 1
            continue
        record = {"first_seen": stamp, "title": job.get("title"), "employer": job.get("employer"),
                  "url": job.get("url")}
        if blocked(job, rules):
            counts["blocklist"] += 1
            record["status"] = "blocklist"
            seen[jid] = record
            continue
        score, warns, drop = score_job(job, rules, lab)
        if drop:
            counts[drop] += 1
            record["status"] = drop
            seen[jid] = record
            continue
        job["score"], job["warnings"] = score, warns
        job["journey"] = maps_link(rules, job)
        record.update(status="scored", score=score)
        seen[jid] = record
        scored.append(job)

    scored.sort(key=lambda j: j["score"], reverse=True)
    min_score, max_jobs = int(rules.get("min_score", 50)), int(rules.get("max_jobs", 10))
    shortlist = []
    for job in scored:
        if job["score"] < min_score:
            counts["below_min_score"] += 1
            seen[job["id"]]["status"] = "below_min_score"
        elif len(shortlist) >= max_jobs:
            counts["over_limit"] += 1
        else:
            shortlist.append(job)
            seen[job["id"]]["status"] = "shown"
    # over-limit jobs are forgotten so they can appear another day
    for job in scored:
        if job not in shortlist and seen[job["id"]]["status"] == "scored":
            del seen[job["id"]]

    cutoff = (today() - dt.timedelta(days=SEEN_DAYS)).isoformat()
    seen = {k: v for k, v in seen.items() if v.get("first_seen", stamp) >= cutoff}

    for i, job in enumerate(shortlist, 1):
        job["number"] = i
    stats = {"date": stamp, "checked": len(incoming), "new": len(merged) - counts["seen_before"],
             "shown": len(shortlist), "filtered": counts}
    save_json(my / "data" / "shortlist.json", {"stats": stats, "jobs": shortlist})
    save_json(my / "data" / "seen.json", seen)
    with open(my / "data" / "stats.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(stats, ensure_ascii=False) + "\n")
    print(f"Checked {stats['checked']}, new {stats['new']}, shown {stats['shown']}.")
    for job in shortlist:
        print(f"{job['number']:>2}. [{job['score']}] {job.get('title')} - {job.get('employer')}")


# ---------- report ----------

CSS = """
body{margin:0;padding:0;background:#f4f5f7;font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:#1d2330}
.wrap{max-width:640px;margin:0 auto;padding:16px}
h1{font-size:20px;margin:8px 0 4px}h2{font-size:16px;margin:24px 0 8px}
.date{color:#5b6475;font-size:13px;margin-bottom:12px}
.card{background:#fff;border-radius:10px;padding:14px 16px;margin:0 0 12px;border:1px solid #e3e6ec}
.num{display:inline-block;min-width:24px;font-weight:700;color:#5b6475}
.t{font-size:16px;font-weight:700}.e{color:#3a4252;margin:2px 0 8px}
.score{float:right;font-weight:700;background:#e8f1ff;color:#1b4fa0;border-radius:12px;padding:2px 10px;font-size:13px}
.row{font-size:14px;margin:3px 0}.why{font-size:14px;margin:8px 0;color:#2b3342}
.warn{font-size:13px;color:#8a4b00;margin:3px 0}
.btn{display:inline-block;margin:10px 8px 0 0;padding:9px 14px;border-radius:8px;background:#1b4fa0;color:#fff!important;text-decoration:none;font-size:14px}
.btn.alt{background:#e8ebf0;color:#1d2330!important}
.foot{font-size:13px;color:#5b6475;margin-top:16px;line-height:1.5}
"""


def esc(x):
    return html.escape(str(x or ""))


def money(job, lab):
    if job.get("salary_text"):
        text = esc(job["salary_text"])
    elif job.get("salary_min") or job.get("salary_max"):
        lo, hi = job.get("salary_min"), job.get("salary_max")
        text = esc(f"{lo:,}" if lo and not hi else f"{hi:,}" if hi and not lo else f"{lo:,} - {hi:,}")
    else:
        return esc(lab["not_stated"])
    return text + (f" ({esc(lab['estimate'])})" if job.get("salary_estimated") else "")


def render(my, rules, data, extras):
    lab = labels(rules)
    jobs, stats = data.get("jobs", []), data.get("stats", {})
    d = today().strftime("%d/%m/%Y")
    out = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><style>{CSS}</style></head><body><div class='wrap'>",
           f"<h1>{esc(lab['title'])}</h1><div class='date'>{d}</div>"]

    if extras.get("mail"):
        out.append(f"<h2>{esc(lab['mail'])}</h2>")
        for m in extras["mail"]:
            out.append(f"<div class='card'><div class='row'>{esc(m.get('text'))}</div></div>")

    if extras.get("investigated"):
        out.append(f"<h2>{esc(lab['investigated'])}</h2>")
        for inv in extras["investigated"]:
            link = f"<a class='btn' href='{esc(inv.get('url'))}'>{esc(lab['advert'])}</a>" if inv.get("url") else ""
            out.append(f"<div class='card'><div class='t'>{esc(inv.get('title'))}</div><div class='e'>{esc(inv.get('employer'))}</div><div class='why'>{esc(inv.get('findings'))}</div>{link}</div>")

    if jobs:
        for j in jobs:
            loc = esc(lab["remote"]) if j.get("work_mode") == "remote" else esc(j.get("location"))
            parts = [f"<div class='card'><span class='score'>{esc(lab['score'])} {j['score']}</span>",
                     f"<div class='t'><span class='num'>{j['number']}.</span> {esc(j.get('title'))}</div>",
                     f"<div class='e'>{esc(j.get('employer') or j.get('recruiter'))} &middot; {loc}</div>",
                     f"<div class='row'><b>{esc(lab['salary'])}:</b> {money(j, lab)}</div>"]
            if j.get("apply_method"):
                parts.append(f"<div class='row'><b>{esc(lab['apply'])}:</b> {esc(j['apply_method'])}</div>")
            if j.get("closing_date"):
                parts.append(f"<div class='row'><b>{esc(lab['closes'])}:</b> {esc(j['closing_date'])}</div>")
            if j.get("why"):
                parts.append(f"<div class='why'><b>{esc(lab['why'])}:</b> {esc(j['why'])}</div>")
            for w in j.get("warnings", []):
                parts.append(f"<div class='warn'>{esc(lab['warnings'])}: {esc(w)}</div>")
            if j.get("url"):
                parts.append(f"<a class='btn' href='{esc(j['url'])}'>{esc(lab['advert'])}</a>")
            if j.get("journey"):
                parts.append(f"<a class='btn alt' href='{esc(j['journey'])}'>{esc(lab['journey'])}</a>")
            parts.append("</div>")
            out.append("".join(parts))
        out.append(f"<div class='foot'>{esc(lab['reply'])}</div>")
    else:
        out.append(f"<div class='card'>{esc(lab['none'])}</div>")

    if extras.get("weekly"):
        out.append(f"<h2>{esc(lab['weekly'])}</h2><div class='card'><div class='row'>{esc(extras['weekly'])}</div></div>")

    if stats:
        filtered = ", ".join(f"{n} {lab['reasons'][k]}" for k, n in stats.get("filtered", {}).items() if n) or "0"
        out.append("<div class='foot'>" + esc(lab["stats"].format(checked=stats.get("checked", 0), new=stats.get("new", 0),
                                                                      shown=stats.get("shown", 0), filtered=filtered)) + "</div>")
    out.append("</div></body></html>")
    subject = (lab["subject"].format(n=len(jobs), d=d) if jobs else lab["subject_none"].format(d=d))
    return subject, "\n".join(out)


def cmd_report(my):
    rules = load_json(my / "scoring-rules.json", {})
    data = load_json(my / "data" / "shortlist.json", {"jobs": [], "stats": {}})
    extras_path = my / "data" / "report-extras.json"
    extras = load_json(extras_path, {})
    subject, body = render(my, rules, data, extras)
    path = my / "reports" / f"report-{today().isoformat()}.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    save_json(my / "data" / "last_report.json",
              {"date": today().isoformat(), "jobs": {str(j["number"]): j for j in data.get("jobs", [])}})
    if extras_path.exists():
        extras_path.unlink()
    worth_sending = bool(data.get("jobs") or extras)
    print(f"REPORT: {path}")
    print(f"SUBJECT: {subject}")
    print(f"WORTH_SENDING: {'yes' if worth_sending else 'no'}")


# ---------- investigate, log, health, weekly ----------

def cmd_investigate(my, refs):
    last = load_json(my / "data" / "last_report.json", {"jobs": {}})
    pending = load_json(my / "data" / "investigate.json", [])
    known = {p["id"] for p in pending}
    tracker = my / "tracker.csv"
    for ref in refs:
        job = last["jobs"].get(str(ref)) or next((j for j in last["jobs"].values() if j.get("id") == ref), None)
        if not job:
            print(f"{ref}: not found in the last report ({last.get('date', 'none')}).")
            continue
        if job["id"] not in known:
            pending.append({"id": job["id"], "requested": today().isoformat(), "job": job})
            known.add(job["id"])
            if tracker.exists():
                with open(tracker, "a", newline="", encoding="utf-8") as f:
                    csv.writer(f).writerow([job["id"], job.get("title"), job.get("employer"), job.get("url"),
                                            today().isoformat(), "investigating", "", "", "", "", ""])
        print(json.dumps(job, ensure_ascii=False, indent=2))
    save_json(my / "data" / "investigate.json", pending)


def cmd_log(my, status, note):
    if status not in ("ok", "nothing", "failed"):
        sys.exit("STATUS must be ok, nothing or failed")
    entry = {"time": dt.datetime.now().isoformat(timespec="minutes"), "status": status, "note": note}
    (my / "data").mkdir(parents=True, exist_ok=True)
    with open(my / "data" / "runs.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print("Logged.")


def read_jsonl(path):
    try:
        with open(path, encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    except FileNotFoundError:
        return []


def cmd_health(my):
    runs = read_jsonl(my / "data" / "runs.jsonl")
    if not runs:
        print("No runs logged yet.")
        return
    good = [r for r in runs if r["status"] in ("ok", "nothing")]
    last_good = dt.date.fromisoformat(good[-1]["time"][:10]) if good else None
    failed_since = [r for r in runs if r["status"] == "failed" and (not last_good or r["time"][:10] >= last_good.isoformat())]
    if last_good:
        gap = (today() - last_good).days
        print(f"Last successful run: {last_good.isoformat()} ({gap} days ago).")
        if gap >= 3:
            print(f"WARNING: {gap} days without a successful run. Check the computer was on and the Claude app open.")
    else:
        print("WARNING: no successful run yet.")
    for r in failed_since[-5:]:
        print(f"FAILED {r['time']}: {r.get('note', '')}")
    for p in sorted((my / "reports").glob("FAILED-*.txt")):
        print(f"FAILED NOTE: {p.name}")


def cmd_weekly(my):
    since = (today() - dt.timedelta(days=7)).isoformat()
    stats = [s for s in read_jsonl(my / "data" / "stats.jsonl") if s["date"] >= since]
    totals = {"checked": sum(s["checked"] for s in stats), "new": sum(s["new"] for s in stats),
              "shown": sum(s["shown"] for s in stats)}
    print(f"Last 7 days: {len(stats)} runs, {totals['checked']} checked, {totals['new']} new, {totals['shown']} shown.")
    tracker = my / "tracker.csv"
    if tracker.exists():
        with open(tracker, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        stages = {}
        for r in rows:
            stages[r.get("stage") or "unknown"] = stages.get(r.get("stage") or "unknown", 0) + 1
        print("Tracker stages: " + (", ".join(f"{k} {v}" for k, v in stages.items()) or "empty"))
        applied = [r for r in rows if (r.get("date_applied") or "") >= since]
        print(f"Applied in last 7 days: {len(applied)}")
        due = [r for r in rows if r.get("follow_up_date") and r["follow_up_date"] <= today().isoformat()
               and r.get("stage") not in ("rejected", "withdrawn", "offer", "accepted")]
        for r in due:
            print(f"Follow-up due: {r.get('title')} - {r.get('employer')} ({r['follow_up_date']})")


# ---------- selftest ----------

def cmd_selftest():
    tmp = Path(tempfile.mkdtemp())
    try:
        my = tmp / "my"
        (my / "data").mkdir(parents=True)
        shutil.copy(ROOT / "template" / "tracker.csv", my / "tracker.csv")
        rules = load_json(ROOT / "template" / "scoring-rules.json", {})
        rules.update(blocklist=["secret corp"], deal_breakers=["commission only"],
                     dislikes=[{"phrase": "weekend", "points": 15}], acceptable_areas=["Madrid", "Getafe"],
                     outside_areas="drop", home_address="Calle Mayor 1, Madrid",
                     salary={"unit": "annual gross", "currency": "EUR", "min": 25000, "target": 32000,
                             "drop_below_min": True}, report_language="es", min_score=40)
        save_json(my / "scoring-rules.json", rules)
        jobs = [
            {"title": "Office Manager", "employer": "Good SL", "location": "Madrid", "url": "https://a/1",
             "salary_max": 33000, "work_mode": "hybrid", "office_days": 3, "role_fit": "strong", "seniority": "match",
             "why": "Encaja", "source": "InfoJobs"},
            {"title": "Office Manager", "employer": "Good SL", "location": "Madrid centro", "url": "https://a/1?ref=x",
             "source": "Indeed"},
            {"title": "Admin", "employer": "Secret Corp", "location": "Madrid", "role_fit": "strong"},
            {"title": "Sales rep", "employer": "X", "location": "Madrid", "summary": "Commission only role"},
            {"title": "Receptionist", "employer": "Far SA", "location": "Sevilla", "role_fit": "good"},
            {"title": "Assistant", "employer": "Low SL", "location": "Getafe", "salary_max": 18000},
            {"title": "Coordinator", "employer": "Weekend SL", "location": "Getafe", "summary": "Weekend work",
             "role_fit": "good", "seniority": "match", "work_mode": "office"},
            {"title": "Analyst", "employer": "Remote Co", "work_mode": "remote", "role_fit": "partial"},
        ]
        save_json(my / "data" / "incoming.json", jobs)
        cmd_score(my)
        short = load_json(my / "data" / "shortlist.json", {})
        names = [j["employer"] for j in short["jobs"]]
        f = short["stats"]["filtered"]
        assert names[0] == "Good SL", names
        assert "Secret Corp" not in names and "Far SA" not in names and "Low SL" not in names, names
        assert f["duplicate"] == 1 and f["blocklist"] == 1 and f["deal_breaker"] == 1, f
        assert f["outside_areas"] == 1 and f["below_min_salary"] == 1, f
        weekend = next(j for j in short["jobs"] if j["employer"] == "Weekend SL")
        assert any("weekend" in w for w in weekend["warnings"]), weekend
        assert short["jobs"][0]["journey"].startswith("https://www.google.com/maps/dir/?api=1"), short["jobs"][0]
        cmd_report(my)
        cmd_investigate(my, ["1"])
        save_json(my / "data" / "incoming.json", jobs)
        cmd_score(my)
        again = load_json(my / "data" / "shortlist.json", {})
        assert again["stats"]["shown"] == 0, again["stats"]
        cmd_log(my, "ok", "selftest")
        cmd_health(my)
        cmd_weekly(my)
        print("\nSELFTEST PASSED")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv):
    if not argv:
        print(__doc__)
        return
    my = ROOT / "my"
    cmd, args = argv[0], argv[1:]
    if cmd == "selftest":
        cmd_selftest()
    elif cmd == "health":
        cmd_health(my)
    elif cmd == "score":
        cmd_score(my)
    elif cmd == "report":
        cmd_report(my)
    elif cmd == "investigate":
        cmd_investigate(my, args)
    elif cmd == "log-run":
        cmd_log(my, args[0] if args else "", " ".join(args[1:]))
    elif cmd == "weekly":
        cmd_weekly(my)
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
