# Roadmap

## v0.1: foundation (current release)
- Lean core template, SPEC template, skills, validator, CI.

## v0.2: proof of use
- Documented real sessions: what the quality gate caught, with before
  and after, including failures. Dated, tool and model named.
- Compatibility verified per tool, replacing "untested" in the README
  table one row at a time, with versions.
- Skill revisions driven by those sessions, noted in the changelog.

## v0.3: tooling
- install.sh and install.ps1 that copy templates and selected skills
  into a project, refusing to overwrite without confirmation.
- Validator checks for broken internal Markdown links.

## Later, if people actually use this
- Split godot-asset-check into its own repository if it finds users.
- Community skill gallery with review criteria.
- Translations beyond English and Brazilian Portuguese.

## Non-goals
- Becoming a giant prompt collection. Lean is the point.
- Supporting every agent format with separate copies. One source,
  adapters only when proven necessary.
