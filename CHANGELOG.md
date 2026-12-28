# Changelog

All notable changes to this project are documented here.
Format follows Keep a Changelog. Versions follow Semantic Versioning.

## [Unreleased]

### Added
- docs/field-sessions.md: first dated field session, building this
  repository under its own rules, with limits stated.
- docs/field-sessions.md: second dated field session, Triage Board
  built in Antigravity, with limits stated. README compatibility
  table marks Antigravity field-tested 2026-12-27.

### Fixed
- tools/check_assets.py: a PNG whose IDAT decompresses to the wrong
  length for its IHDR geometry now fails. Before, a 128x32 RGBA
  header with a single decompressed byte passed every check.
  Decompressed bytes are counted in fixed blocks and discarded,
  so a crafted header cannot force a huge allocation.
  Test suite: 40 to 46 tests.

## [0.1.0] - 2026-12-26

First public release.

### Added
- Lean AGENTS.md template with quality gate and done criterion, plus
  this repository's own AGENTS.md using the same system.
- SPEC.md template: goal, users, scope, milestones, done criterion.
- Ten skills with positive and negative triggers: spec-first, triage,
  spreadsheet-data, executive-writing, code-review, research-brief,
  debugging, testing, delegation, and godot-asset-check as the example
  domain skill.
- Three dependency-free Python tools with unit tests and CI on Ubuntu
  and Windows: tools/validate.py (structure), tools/triage.py
  (weighted scorer), tools/check_assets.py (PNG sprite checker).
- Docs: quality gate rationale with origin and calibration, and how
  the three layers work, with diagram.
- Worked examples based on real workflow patterns, synthetic data
  labeled, including runnable example assets.
- README in English and Brazilian Portuguese.
