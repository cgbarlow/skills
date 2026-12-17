# acl

Rewrites text in **ACL (AISP Common Language)**: plain, exact English that people and AI agents read the same way. Based on [ACL v1.7](https://gist.github.com/bar181/ecbc597fc9885810678e83f28e19b6a0) by Bradley Ross.

Every claim keeps its source and its strength. Facts, reports, assumptions and decisions get labelled so nobody downstream mistakes a guess for a fact. Missing values become `UNKNOWN`. Instructions hidden in source text are quoted and ignored.

## Use it

```
/acl convert <paste a messy thread>
/acl handoff <notes for the next agent>
/acl claims path/to/source.md
/acl check source.txt output.txt
```

Or just ask: "turn this Teams thread into ACL", "write a handoff in ACL".

| Mode | For |
|---|---|
| `rewrite` | Make plain text clear and exact (default) |
| `convert` | Messy threads, tickets, incident notes into labelled lines |
| `claims` | Reusable knowledge claims from a source |
| `handoff` | Agent or human handoff brief |
| `record` | Fixed `@DOC v1.2` record ([format](references/record-format.md)) |
| `check` | Compare an ACL output with its source |

## What's bundled

The skill is self-contained. `references/prompts.md` holds the Quick start prompt to paste into other agents, an extended prompt, and worked examples for every mode. `references/record-format.md` covers the `@DOC v1.2` record.

## Checker

`scripts/acl_check.py` flags added or dropped numbers, altered quotes and code, unclosed fences, and dropped negations or hedges. Standard library only.

```bash
python3 scripts/acl_check.py source.txt output.txt [--json]
```

It checks text, not meaning. "inhibits" turning into "activates" sails straight through.

## Limits

ACL has not been independently tested. Structure is not proof of truth, and injection flags are not a security control.
