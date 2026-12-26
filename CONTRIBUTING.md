# Contributing

Thanks for helping keep agent setups lean and useful.

## A good skill

- One folder under `skills/`, named in kebab-case, with a `SKILL.md`.
- Frontmatter with `name` matching the folder and a `description` that says when to use it.
- Concrete steps, not vibes.
- The full anatomy: `## Use when`, `## Inputs`, `## Workflow`, `## Output`, `## Pitfalls` and `## Done when` with observable checks. The validator enforces it.
- One real example, in the skill or under `examples/`.

## Before opening a pull request

```bash
python3 tools/validate.py .
python3 -m unittest discover -s tests
```

Both must pass. CI runs the same checks on every push and pull request.

Keep the core template under 100 lines. Detail belongs in skills, loaded only when needed.

## Issues

Bug reports, skill requests and real-world setups that worked or failed are all welcome. If a skill produced generic output for you, say what context was missing. That is exactly the failure this project exists to prevent.
