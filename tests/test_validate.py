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
## Skills
- `skills/demo/SKILL.md` for demonstrations.
"""

GOOD_SKILL = """---
name: demo
description: Use when demonstrating the validator with a description long enough to route on.
---

## Use when
Always, in tests.

## Inputs
A temporary folder.

## Workflow
1. Run the validator.

## Output
A verdict.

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

    def test_heading_inside_code_fence_does_not_count(self):
        skill = GOOD_SKILL.replace("## Workflow", "```\n## Workflow\n```")
        root = self.make_root(skill=skill)
        problems = validate.check_skills(root)
        self.assertTrue(any("Workflow" in p for p in problems))

    def test_similar_heading_does_not_count(self):
        root = self.make_root(skill=GOOD_SKILL.replace("## Workflow", "## WorkflowXYZ"))
        self.assertTrue(validate.check_skills(root))

    def test_quoted_name_and_comment_pass(self):
        skill = GOOD_SKILL.replace("name: demo", 'name: "demo" # the demo skill')
        root = self.make_root(skill=skill)
        self.assertEqual(validate.check_skills(root), [])

    def test_duplicate_frontmatter_key_fails(self):
        skill = GOOD_SKILL.replace("name: demo", "name: wrong\nname: demo")
        root = self.make_root(skill=skill)
        problems = validate.check_skills(root)
        self.assertTrue(any("duplicate" in p for p in problems))

    def test_non_utf8_skill_reports_cleanly(self):
        root = self.make_root()
        path = os.path.join(root, "skills", "demo", "SKILL.md")
        with open(path, "wb") as handle:
            handle.write(b"---\nname: demo\ndescription: caf\xe9\n---\n")
        problems = validate.check_skills(root)
        self.assertTrue(any("UTF-8" in p for p in problems))

    def test_loose_file_in_skills_is_ignored(self):
        root = self.make_root()
        write(os.path.join(root, "skills", "README.md"), "# index\n")
        self.assertEqual(validate.check_skills(root), [])

    def test_placeholder_in_agents_fails(self):
        agents = GOOD_AGENTS.replace("Goal: test", "Goal: <one sentence goal>")
        root = self.make_root(agents=agents)
        problems = validate.check_agents(root)
        self.assertTrue(any("placeholder" in p for p in problems))

    def test_missing_skill_reference_fails(self):
        agents = GOOD_AGENTS + "\n- `skills/ghost/SKILL.md`\n"
        root = self.make_root(agents=agents)
        problems = validate.check_agents(root)
        self.assertTrue(any("ghost" in p for p in problems))

    def test_main_exit_codes(self):
        root = self.make_root()
        self.assertEqual(validate.main([root]), 0)
        empty = self.make_root(agents=None, skill=None)
        self.assertEqual(validate.main([empty]), 1)


if __name__ == "__main__":
    unittest.main()
