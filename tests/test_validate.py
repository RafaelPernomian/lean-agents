import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import validate  # noqa: E402


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


GOOD_AGENTS = """# AGENTS.md
## Project
- Goal: test
## Commands
- Test: true
## Quality gate
Stop before generic output.
## Done criterion
Tests pass.
"""

GOOD_SKILL = """---
name: demo
description: Use when demonstrating the validator with a description long enough to route on.
---

## Use when
Always, in tests.

## Workflow
1. Run the validator.

## Pitfalls
- Forgetting a section.

## Done when
It passes.
"""


class ValidateTest(unittest.TestCase):
    def make_root(self, agents=GOOD_AGENTS, skill=GOOD_SKILL):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        if agents is not None:
            write(os.path.join(tmp.name, "AGENTS.md"), agents)
        if skill is not None:
            write(os.path.join(tmp.name, "skills", "demo", "SKILL.md"), skill)
        return tmp.name

    def test_good_setup_passes(self):
        root = self.make_root()
        self.assertEqual(validate.check_agents(root), [])
        self.assertEqual(validate.check_skills(root), [])

    def test_oversized_agents_fails(self):
        root = self.make_root(agents=GOOD_AGENTS + "\n" * 120)
        problems = validate.check_agents(root)
        self.assertTrue(any("line budget" in p for p in problems))

    def test_missing_agents_section_fails(self):
        root = self.make_root(agents=GOOD_AGENTS.replace("## Quality gate", "## Rules"))
        problems = validate.check_agents(root)
        self.assertTrue(any("Quality gate" in p for p in problems))

    def test_skill_name_mismatch_fails(self):
        root = self.make_root(skill=GOOD_SKILL.replace("name: demo", "name: other"))
        problems = validate.check_skills(root)
        self.assertTrue(any("expected 'demo'" in p for p in problems))

    def test_short_description_fails(self):
        root = self.make_root(
            skill=GOOD_SKILL.replace(
                "Use when demonstrating the validator with a description long enough to route on.",
                "Demo.",
            )
        )
        problems = validate.check_skills(root)
        self.assertTrue(any("description" in p for p in problems))

    def test_skill_without_done_section_fails(self):
        root = self.make_root(skill=GOOD_SKILL.replace("## Done when", "## Finish"))
        problems = validate.check_skills(root)
        self.assertTrue(any("Done when" in p for p in problems))

    def test_oversized_skill_fails(self):
        root = self.make_root(skill=GOOD_SKILL + "\n" * 160)
        problems = validate.check_skills(root)
        self.assertTrue(any("line budget" in p for p in problems))

    def test_missing_agents_file_fails(self):
        root = self.make_root(agents=None)
        self.assertTrue(validate.check_agents(root))


if __name__ == "__main__":
    unittest.main()
