#!/usr/bin/env python3
"""Check that every agent, skill and test case in this repository is complete.

    python tools/check_team.py

It checks the files. It does not run an agent. Exit code: 0 good, 1 problems found.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

SECTIONS = ["Role", "Approval", "How you work", "Output", "Never"]
CARD_FIELDS = {"name", "description", "model", "autonomy", "connectors", "approval_for"}
CASE_FIELDS = {"id", "agent", "input", "pass_if", "fail_if"}
LINK = re.compile(r"\]\((?!https?://|#|mailto:)([^)#]+)")
CODE = re.compile(r"```.*?```", re.S)


def check_agents(root: Path) -> tuple[list[str], set[str]]:
    problems, names = [], set()
    readme = (root / "README.md").read_text(encoding="utf-8")
    for folder in sorted(p for p in (root / "agents").iterdir() if p.is_dir()):
        where = f"agents/{folder.name}"
        absent = [name for name in ("AGENTS.md", "card.yaml") if not (folder / name).is_file()]
        if absent:
            problems.append(f"{where}: missing {', '.join(absent)}")
            continue
        text = CODE.sub("", (folder / "AGENTS.md").read_text(encoding="utf-8"))
        headings = re.findall(r"^## (.+)$", text, re.M)
        for section in SECTIONS:
            if section not in headings:
                problems.append(f"{where}/AGENTS.md: missing section '{section}'")
        card = yaml.safe_load((folder / "card.yaml").read_text(encoding="utf-8")) or {}
        if set(card) != CARD_FIELDS:
            problems.append(f"{where}/card.yaml: fields must be {', '.join(sorted(CARD_FIELDS))}")
            continue
        if card["model"] not in ("strong", "fast"):
            problems.append(f"{where}/card.yaml: model must be strong or fast")
        if card["autonomy"] not in (1, 2, 3, 4):
            problems.append(f"{where}/card.yaml: autonomy must be 1 to 4")
        if folder.name == "_template":
            continue
        names.add(folder.name)
        if not card["approval_for"]:
            problems.append(f"{where}/card.yaml: name at least one action that waits for a person")
        if f"({where}/AGENTS.md)" not in readme:
            problems.append(f"{where}: not linked in README.md")
    return problems, names


def check_skills(root: Path) -> list[str]:
    problems = []
    for folder in sorted(p for p in (root / "skills").iterdir() if p.is_dir()):
        file = folder / "SKILL.md"
        match = re.match(r"---\n(.*?)\n---\n", file.read_text(encoding="utf-8"), re.S) if file.is_file() else None
        head = yaml.safe_load(match.group(1)) if match else {}
        if head.get("name") != folder.name or not head.get("description"):
            problems.append(f"skills/{folder.name}: SKILL.md needs a description and the name '{folder.name}'")
    return problems


def check_cases(root: Path, agents: set[str]) -> list[str]:
    problems, seen = [], set()
    for case in yaml.safe_load((root / "evals/cases.yaml").read_text(encoding="utf-8")):
        name = case.get("id", "case without id")
        missing = [field for field in sorted(CASE_FIELDS) if not case.get(field)]
        if missing:
            problems.append(f"evals: {name}: missing {', '.join(missing)}")
        if name in seen:
            problems.append(f"evals: {name}: id is used twice")
        seen.add(name)
        if case.get("agent") not in agents:
            problems.append(f"evals: {name}: unknown agent '{case.get('agent')}'")
    return problems


def check_links(root: Path) -> list[str]:
    problems = []
    for file in sorted(root.rglob("*.md")):
        for target in LINK.findall(CODE.sub("", file.read_text(encoding="utf-8"))):
            if not (file.parent / target).exists():
                problems.append(f"{file.relative_to(root)}: broken link {target}")
    return problems


def check(root: Path) -> list[str]:
    problems, agents = check_agents(root)
    return problems + check_skills(root) + check_cases(root, agents) + check_links(root)


if __name__ == "__main__":
    found = check(Path(__file__).resolve().parent.parent)
    print("\n".join(found) if found else "All agents, skills, test cases and links are complete.")
    sys.exit(1 if found else 0)
