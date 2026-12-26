#!/usr/bin/env python3
"""Validate a lean-agents setup.

Checks that keep the system honest:
- AGENTS.md exists (or templates/AGENTS.md in this repo), stays within the
  line budget, and carries the required sections.
- Every skill under skills/ has frontmatter with a name matching its folder
  and a trigger description long enough to route on.
- Every skill has Use when, Workflow, Pitfalls and Done when sections,
  and stays lean enough to load on demand.

Usage: python3 tools/validate.py [project-root]
Exit code 0 when valid, 1 with one problem per line otherwise.
No dependencies beyond the standard library.
"""

import os
import sys

MAX_AGENTS_LINES = 100
MAX_SKILL_LINES = 140
MIN_DESCRIPTION_CHARS = 60
REQUIRED_AGENTS_SECTIONS = ("## Project", "## Commands", "## Quality gate", "## Done criterion")
REQUIRED_SKILL_SECTIONS = ("## Use when", "## Workflow", "## Pitfalls", "## Done when")


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def parse_frontmatter(text):
    """Return (fields, body). Fields is empty when frontmatter is absent."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    fields = {}
    for line in text[3:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields, text[end + 4:]


def find_agents_file(root):
    for candidate in ("AGENTS.md", os.path.join("templates", "AGENTS.md")):
        path = os.path.join(root, candidate)
        if os.path.isfile(path):
            return path
    return None


def check_agents(root):
    path = find_agents_file(root)
    if path is None:
        return ["AGENTS.md not found (looked in root and templates/)"]
    text = read(path)
    problems = []
    lines = text.splitlines()
    if len(lines) > MAX_AGENTS_LINES:
        problems.append(
            f"{os.path.relpath(path, root)} has {len(lines)} lines, "
            f"over the {MAX_AGENTS_LINES} line budget. Move detail into skills."
        )
    for section in REQUIRED_AGENTS_SECTIONS:
        if section not in text:
            problems.append(f"{os.path.relpath(path, root)} is missing section '{section}'")
    return problems


def check_skills(root):
    skills_dir = os.path.join(root, "skills")
    if not os.path.isdir(skills_dir):
        return ["skills/ directory not found"]
    problems = []
    names = sorted(os.listdir(skills_dir))
    if not names:
        return ["skills/ is empty"]
    for name in names:
        path = os.path.join(skills_dir, name, "SKILL.md")
        if not os.path.isfile(path):
            problems.append(f"skills/{name}/SKILL.md not found")
            continue
        text = read(path)
        fields, _body = parse_frontmatter(text)
        if fields.get("name") != name:
            problems.append(
                f"skills/{name}/SKILL.md frontmatter name is "
                f"'{fields.get('name', '')}', expected '{name}'"
            )
        description = fields.get("description", "")
        if len(description) < MIN_DESCRIPTION_CHARS:
            problems.append(
                f"skills/{name}/SKILL.md description is {len(description)} chars, "
                f"under {MIN_DESCRIPTION_CHARS}. Say when to use the skill."
            )
        for section in REQUIRED_SKILL_SECTIONS:
            if section not in text:
                problems.append(f"skills/{name}/SKILL.md is missing section '{section}'")
        lines = len(text.splitlines())
        if lines > MAX_SKILL_LINES:
            problems.append(
                f"skills/{name}/SKILL.md has {lines} lines, over the "
                f"{MAX_SKILL_LINES} line budget. Split or trim it."
            )
    return problems


def main(argv):
    root = argv[1] if len(argv) > 1 else "."
    problems = check_agents(root) + check_skills(root)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1
    print("OK: AGENTS.md within budget, all skills valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
