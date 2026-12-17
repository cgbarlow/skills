# Changelog

All notable changes to the **acl** skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this skill follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-18

Initial release.

### Added

- **`acl` skill** applying Bradley Ross's ACL v1.7 writing standard, with six modes: rewrite, convert, claims, handoff, record, check.
- **`/acl` slash command** (`commands/acl.md`) taking an optional mode, then text, a file path, or nothing (uses the latest text in the conversation).
- `references/prompts.md` with the ACL Quick start prompt, an extended prompt for hard inputs, and worked examples for convert, claims, handoff and record, so the skill needs no outside lookups.
- `references/record-format.md` for the optional `@DOC v1.2` record.
- `scripts/acl_check.py`, an independent standard-library checker for added or missing values, protected-text mismatches, unclosed fences and dropped negations or hedges, with `--json` output.
- `evals/evals.json` with behaviour test cases.
