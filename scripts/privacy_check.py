#!/usr/bin/env python3
"""Scan tracked files for personal data before a push.

Flags email addresses, phone numbers and any names listed in the
untracked file privacy-names.txt (one per line). Exit code 1 if anything
is found.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\w.])(?:\+\d{1,3}[\s-]?)?(?:\(?\d{2,4}\)?[\s-]?){2,4}\d{3,4}(?![\w.])")
ALLOWED_EMAIL = re.compile(r"@(example\.(com|org|net)|users\.noreply\.github\.com)$", re.I)


def tracked_files():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        files = [ROOT / f for f in out.splitlines()]
        untracked = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT,
                                   capture_output=True, text=True, check=True).stdout
        files += [ROOT / f for f in untracked.splitlines()]
        return files
    except (subprocess.CalledProcessError, FileNotFoundError):
        return [p for p in ROOT.rglob("*") if p.is_file() and "my" not in p.relative_to(ROOT).parts
                and ".git" not in p.parts]


def main():
    names_file = ROOT / "privacy-names.txt"
    names = []
    if names_file.exists():
        names = [n.strip() for n in names_file.read_text(encoding="utf-8").splitlines() if n.strip()]
    else:
        print("Note: no privacy-names.txt found, so only emails and phone numbers are checked.")

    problems = []
    for path in tracked_files():
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"} or not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if rel.as_posix() in {"privacy-names.txt", "scripts/privacy_check.py"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for n, line in enumerate(text.splitlines(), 1):
            for m in EMAIL.findall(line):
                if not ALLOWED_EMAIL.search(m):
                    problems.append(f"{rel}:{n}: email address {m}")
            for m in PHONE.findall(line):
                digits = re.sub(r"\D", "", m)
                if len(digits) >= 9 and not re.fullmatch(r"(19|20)\d{6}", digits):
                    problems.append(f"{rel}:{n}: possible phone number {m.strip()}")
            low = line.lower()
            for name in names:
                if name.lower() in low:
                    problems.append(f"{rel}:{n}: listed name '{name}'")

    if problems:
        print("Personal data check FAILED:")
        for p in problems:
            print("  " + p)
        sys.exit(1)
    print("Personal data check passed.")


if __name__ == "__main__":
    main()
