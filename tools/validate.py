#!/usr/bin/env python3
"""Validate a lean-agents setup.

Checks that keep the system honest:
- AGENTS.md exists (or templates/AGENTS.md in this repo), stays within the
  line budget, carries the required sections, has no leftover <placeholder>
  markers, and only references skills that exist.
- Every skill under skills/ has frontmatter with a name matching its folder
  and a trigger description long enough to route on.
- Every skill has Use when, Inputs, Workflow, Output, Pitfalls and
  Done when sections, as real headings outside code fences, and stays lean
  enough to load on demand.

Frontmatter subset, by design: plain scalars only, one key per line.
Quotes and trailing comments are accepted; multiline YAML values are not.
That keeps the parser dependency-free and the format predictable.

Usage: python3 tools/validate.py [project-root]
Exit code 0 when valid, 1 with one problem per line otherwise.
No dependencies beyond the standard library. Requires Python 3.9+.
"""

import argparse
import os
import re
import sys

MAX_AGENTS_LINES = 100
MAX_SKILL_LINES = 160
MIN_DESCRIPTION_CHARS = 60
REQUIRED_AGENTS_SECTIONS = ("Project", "Commands", "Quality gate", "Done criterion")
REQUIRED_SKILL_SECTIONS = ("Use when", "Inputs", "Workflow", "Output", "Pitfalls", "Done when")
PLACEHOLDER_RE = re.compile(r"<(?!(?:details|summary|br|hr|img|a|p|div|span|table|tr|td|th|ul|ol|li|code|pre|em|strong)\b)[a-z][^>\n]{2,}>")
SKILL_REF_RE = re.compile(r"skills[/\\]([a-z0-9-]+)[/\\]SKILL\.md")


def read(path: str) -> str:
    """Read UTF-8 text, tolerating a BOM. Raises ValueError with a clear
    message instead of leaking a traceback for non-UTF-8 files."""
    try:
        with open(path, encoding="utf-8-sig") as handle:
            return handle.read()
    except UnicodeDecodeError:
        raise ValueError(f"{path} is not valid UTF-8. Re-save it as UTF-8.")
    except OSError as error:
        raise ValueError(f"cannot read {path}: {error.strerror or error}")


def strip_comments(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    if "<!--" in text:
        text = text[:text.index("<!--")]
    return text


def headings(text: str) -> set:
    """Level-2 heading titles that are real headings, ignoring code fences."""
    found = set()
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^##\s+(.+?)\s*#*\s*$", line)
        if match:
            found.add(match.group(1))
    return found


def parse_frontmatter(text: str) -> tuple:
    """Return (fields, body, problems) for the documented YAML subset."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}, text, ["frontmatter not found or malformed"]
    end = -1
    for match in re.finditer(r"^---\s*$", text[3:], flags=re.MULTILINE):
        end = 3 + match.start() - 1
        break
    if end == -1:
        return {}, text, ["frontmatter not found or malformed"]
    fields, problems = {}, []
    for line in text[3:end].splitlines():
        if not line.strip() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key, value = key.strip(), value.strip()
        if key in fields:
            problems.append(f"duplicate frontmatter key '{key}'")
        if value[:1] in ("'", '"'):
            closing = value.find(value[0], 1)
            if closing != -1:
                value = value[1:closing]
        elif " #" in value:
            value = value.split(" #", 1)[0].strip()
        fields[key] = value
    return fields, text[end + 4:], problems


def find_agents_file(root: str):
    for candidate in ("AGENTS.md", os.path.join("templates", "AGENTS.md")):
        path = os.path.join(root, candidate)
        if os.path.isfile(path):
            return path
    return None


def check_agents(root: str) -> list:
    path = find_agents_file(root)
    if path is None:
        return ["AGENTS.md not found (looked in root and templates/)"]
    label = os.path.relpath(path, root)
    try:
        text = read(path)
    except ValueError as error:
        return [str(error)]
    problems = []
    lines = text.splitlines()
    if len(lines) > MAX_AGENTS_LINES:
        problems.append(
            f"{label} has {len(lines)} lines, over the {MAX_AGENTS_LINES} "
            "line budget. Move detail into skills."
        )
    cleaned = strip_comments(text)
    found = headings(cleaned)
    for chunk in re.split(r"^##\s+", cleaned, flags=re.MULTILINE)[1:]:
        title, _, content = chunk.partition("\n")
        if title.strip().rstrip("#").strip() in REQUIRED_AGENTS_SECTIONS \
                and not content.strip():
            problems.append(
                f"{label} section '## {title.strip()}' is empty")
    for section in REQUIRED_AGENTS_SECTIONS:
        if section not in found:
            problems.append(f"{label} is missing section '## {section}'")
    is_template = os.path.basename(os.path.dirname(path)) == "templates"
    if not is_template:
        placeholders = sorted(set(PLACEHOLDER_RE.findall(text)))
        if placeholders:
            problems.append(
                f"{label} still has template placeholders: "
                + ", ".join(placeholders[:5])
                + ". Edit them before validating."
            )
    unfenced = []
    in_fence = False
    for line in strip_comments(text).splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if not in_fence:
            unfenced.append(line)
    referenced = set(SKILL_REF_RE.findall("\n".join(unfenced)))
    for name in sorted(referenced):
        if not os.path.isfile(os.path.join(root, "skills", name, "SKILL.md")):
            problems.append(f"{label} references missing skill 'skills/{name}/SKILL.md'")
    skills_dir = os.path.join(root, "skills")
    if os.path.isdir(skills_dir):
        installed = {
            name for name in os.listdir(skills_dir)
            if os.path.isdir(os.path.join(skills_dir, name))
        }
        for name in sorted(installed - referenced):
            problems.append(
                f"skill 'skills/{name}' is installed but not routed in {label}. "
                "Reference it or delete the folder."
            )
    return problems


def check_skills(root: str) -> list:
    skills_dir = os.path.join(root, "skills")
    if not os.path.isdir(skills_dir):
        return ["skills/ directory not found"]
    names = sorted(
        name for name in os.listdir(skills_dir)
        if os.path.isdir(os.path.join(skills_dir, name)) and not name.startswith(".")
    )
    if not names:
        return ["skills/ has no skill folders"]
    problems = []
    for name in names:
        path = os.path.join(skills_dir, name, "SKILL.md")
        label = f"skills/{name}/SKILL.md"
        if not os.path.isfile(path):
            problems.append(f"{label} not found")
            continue
        try:
            text = read(path)
        except ValueError as error:
            problems.append(str(error))
            continue
        fields, body, fm_problems = parse_frontmatter(text)
        problems.extend(f"{label}: {p}" for p in fm_problems)
        if fields.get("name") != name:
            problems.append(
                f"{label} frontmatter name is '{fields.get('name', '')}', "
                f"expected '{name}'"
            )
        description = fields.get("description", "")
        if len(description) < MIN_DESCRIPTION_CHARS:
            problems.append(
                f"{label} description is {len(description)} chars, under "
                f"{MIN_DESCRIPTION_CHARS}. Say when to use the skill."
            )
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            problems.append(f"skills/{name} folder name is not kebab-case")
        if description and not description.startswith("Use when"):
            problems.append(
                f"{label} description should start with 'Use when' so the "
                "trigger survives truncation"
            )
        body = strip_comments(body)
        found = headings(body)
        for section in REQUIRED_SKILL_SECTIONS:
            if section not in found:
                problems.append(f"{label} is missing section '## {section}'")
        sections = re.split(r"^##\s+", body, flags=re.MULTILINE)[1:]
        for chunk in sections:
            title, _, content = chunk.partition("\n")
            if title.strip().rstrip("#").strip() in REQUIRED_SKILL_SECTIONS \
                    and not content.strip():
                problems.append(f"{label} section '## {title.strip()}' is empty")
        lines = len(text.splitlines())
        if lines > MAX_SKILL_LINES:
            problems.append(
                f"{label} has {lines} lines, over the {MAX_SKILL_LINES} "
                "line budget. Split or trim it."
            )
    return problems


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate a lean-agents setup: AGENTS.md budget and "
        "sections, skill frontmatter and anatomy."
    )
    parser.add_argument("root", nargs="?", default=".",
                        help="project root to validate (default: current directory)")
    args = parser.parse_args(argv)
    problems = check_agents(args.root) + check_skills(args.root)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1
    print("OK: AGENTS.md within budget, all skills valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
