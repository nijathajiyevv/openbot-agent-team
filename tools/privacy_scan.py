#!/usr/bin/env python3
"""Look for private details before you publish a repository.

    python tools/privacy_scan.py .

It looks for email addresses, phone numbers, keys, home folder paths, internal ids
and IP addresses. For names, clients and addresses, write one term per line in a file
called .private-terms. That file is in .gitignore, so the list itself is never published.

It prints the file, the line number and the kind, never the value.
Exit code: 0 clean, 1 something found. A clean result is not proof: read the files too.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

PATTERNS = {
    "email address": re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b"),
    "phone number": re.compile(r"(?<![\w.])\+\d[\d ()-]{7,16}\d\b"),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "token": re.compile(
        r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}|sk-[\w-]{20,}|xox[abprs]-[\w-]{10,}"
        r"|AKIA[0-9A-Z]{16}|AIza[\w-]{35}|\d{8,10}:[\w-]{35})"
    ),
    "home folder path": re.compile(r"(?:/Users/|/home/|C:\\Users\\)(?!<|you\b|runner\b)[\w.-]+"),
    "internal id": re.compile(r"\b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b", re.I),
    "IP address": re.compile(r"\b(?!127\.|0\.0\.0\.0)(?:\d{1,3}\.){3}\d{1,3}\b"),
}
# Reserved for documentation (RFC 2606), or public by design.
ALLOWED = re.compile(r"@(?:[\w-]+\.)*example\.(?:com|org|net)$|@users\.noreply\.github\.com$", re.I)


def list_files(root: Path) -> list[Path]:
    """Files that Git would publish. Outside a Git repository: every file."""
    git = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        capture_output=True,
    )
    if git.returncode == 0:
        return [root / name for name in git.stdout.decode().split("\0") if name]
    return [p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts]


def scan(root: Path) -> list[str]:
    terms_file = root / ".private-terms"
    lines = terms_file.read_text(encoding="utf-8").splitlines() if terms_file.is_file() else []
    terms = [t.strip().casefold() for t in lines if t.strip() and not t.startswith("#")]
    found = []
    for path in sorted(list_files(root)):
        if not path.is_file() or path.name == ".private-terms":
            continue
        name = path.relative_to(root).as_posix()
        if any(term in name.casefold() for term in terms):
            found.append(f"{name}: private term in the file name")
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            found.append(f"{name}: not a text file, check it by hand")
            continue
        for number, line in enumerate(text.splitlines(), 1):
            for kind, pattern in PATTERNS.items():
                if any(not ALLOWED.search(m.group()) for m in pattern.finditer(line)):
                    found.append(f"{name}:{number}: {kind}")
            if any(term in line.casefold() for term in terms):
                found.append(f"{name}:{number}: private term")
    return found


if __name__ == "__main__":
    results = scan(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
    print("\n".join(results) if results else "No private details found.")
    sys.exit(1 if results else 0)
