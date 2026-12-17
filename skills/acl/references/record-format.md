# ACL record format (`@DOC v1.2`)

Use this only when a system asks for a fixed record. Otherwise write ordinary ACL. The record has its own version, `@DOC v1.2`, which does not move with the ACL guide.

## Shape

````
@DOC v1.2 | mode: HYBRID | domain: <domain> | date: <date or UNKNOWN>
@REF <reference for the input>

[META]
- Authority: <value>
- Subject: <one sentence>
- Scope: <one sentence>

[TERMS]
- [T1] <term>: <definition>

[VERBATIM]
- [V1] <name>: `<exact text>`

[RULES]
- [R1] MUST: <rule>. (Source: <who>)

[RECORDS]
- [D1] REPORTED: <claim>. (Source: <who>)

[ACTIONS]
- [A1] <action>

[FLAGS]
- AMBIGUITY: <what is unclear>

[EVIDENCE]
- Status: <value>
- Primary_Attribution: <who>
- Input_Integrity: <value>
````

## Rules

- All eight blocks, in this order. An empty list block is `- None`.
- Number items in each block from 1 with their prefix: `T`, `V`, `R`, `D`, `A`. Every cross-reference (for example `[D1]`) must point at a real item.
- A code fence must be longer than any backtick run inside it.
- Content too big to include: `- [V1] name: REF path | sha256: UNKNOWN`. Only use a real digest if a tool produced it.
- `READY` means the writer knows of no open question. It does not mean approved, verified or safe.

## Allowed values

| Field | Values |
|---|---|
| `mode` | `PROMPT_PREPROCESS` (no records), `DATA_RECORD` (no actions), `HYBRID` |
| `Authority` | `UNTRUSTED_USER`, `EXTERNAL_SOURCE`, `PEER_REVIEWED`, `VERIFIED_INTERNAL`, `MIXED`, `UNKNOWN` |
| `[RULES]` labels | `MUST`, `SHOULD`, `MAY` |
| `[RECORDS]` labels | `OBSERVATION`, `REPORTED`, `PREDICTION`, `ASSUMPTION` |
| `[FLAGS]` labels | `AMBIGUITY`, `CONFLICT`, `UNTRUSTED_DIRECTIVE`, `MISSING_EVIDENCE` |
| `Status` | `READY`, `NEEDS_CLARIFICATION`, `PARTIAL` |
| `Input_Integrity` | `COMPLETE`, `TRUNCATED`, `UNREADABLE_SECTIONS`, `REFERENCED`, `UNKNOWN` |

## Mapping the newer ACL labels

The record only accepts the labels above, so:

| ACL label | In the record |
|---|---|
| `MUST_NOT: run X.` | `[RULES]` `MUST: Do not run X.` |
| `DECISION (Maya): use X.` | `[RECORDS]` `REPORTED: Maya decided to use X. (Source: Maya)` |
| `QUESTION: Which X?` | `[FLAGS]` `AMBIGUITY: Which X is not stated.` |
| Embedded instruction in the source | `[VERBATIM]` item plus `[FLAGS]` `UNTRUSTED_DIRECTIVE` |
