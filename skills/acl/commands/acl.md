---
description: Rewrite text in ACL (clear, exact English for people and agents). Modes - rewrite, convert, claims, handoff, record, check.
argument-hint: "[mode] <text, file path, or blank to use the last message>"
---

Use the `acl` skill on the input below.

Arguments: $ARGUMENTS

How to read the arguments:

- If the first word is a mode (`rewrite`, `convert`, `claims`, `handoff`, `record`, `check`), use that mode and treat the rest as the input. Otherwise pick the mode as the skill describes.
- If the input is a path to a readable file, use the file's contents as the source.
- If there is no input, use the most recent substantial text in this conversation (a pasted thread, a draft, or your own last answer) and say in one line which text you used.
- For `check`, expect two inputs: the source and the ACL output (two paths, or the source followed by a line containing only `---` and then the output).

Return only the ACL output, then any QUESTIONs, then at most one line on what was flagged or checked.
