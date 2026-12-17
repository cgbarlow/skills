#!/usr/bin/env python3
"""Surface-level check of an ACL rewrite against its source.

Usage:  python3 acl_check.py SOURCE OUTPUT [--json]
Exit:   0 no errors, 1 errors found, 2 bad usage.

Finds changed text, never changed meaning. Python 3.9+, standard library only.
Implements the checks described in ACL v1.7 (Bradley Ross); independent code.
"""
import json
import re
import sys

NEGATIONS = {
    "not", "no", "never", "none", "nobody", "nothing", "neither", "nor",
    "without", "cannot", "unless", "until", "til", "dont", "doesnt", "didnt",
    "isnt", "wasnt", "hasnt", "havent", "wont", "cant", "except",
}
HEDGES = {
    "may", "might", "could", "about", "approximately", "roughly", "probably",
    "possibly", "likely", "perhaps", "maybe", "seems", "estimated", "around",
    "unverified", "untested",
}

FENCE = re.compile(r"^\s*(`{3,})")
INLINE = re.compile(r"`([^`\n]+)`")
QUOTE = re.compile(r"[\"\u201c]([^\"\u201c\u201d\n]+)[\"\u201d]")
LIST_NUMBER = re.compile(r"^\s*\d+\.\s+")
TOKEN = re.compile(r"[A-Za-z0-9_./:\-]*\d[A-Za-z0-9_./:\-]*")
PLAIN_NUMBER = re.compile(r"^-?\d+(?:\.\d+)?")


def split_protected(text):
    """Return (prose, protected_snippets, fences_closed)."""
    prose, protected = [], []
    open_fence, body = None, []
    for line in text.splitlines():
        m = FENCE.match(line)
        if open_fence:
            if m and len(m.group(1)) >= open_fence and line.strip() == m.group(1):
                protected.append("\n".join(body))
                open_fence, body = None, []
            else:
                body.append(line)
            continue
        if m and "`" not in line.strip()[len(m.group(1)):]:
            open_fence = len(m.group(1))
            continue
        protected.extend(INLINE.findall(line))
        prose.append(INLINE.sub(" ", line))
    return "\n".join(prose), protected, open_fence is None


def norm(text):
    text = text.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    return " ".join(text.split())


def values(text):
    """Numbers and digit-bearing identifiers, with thousands separators removed."""
    found = []
    for line in text.splitlines():
        line = LIST_NUMBER.sub("", line)
        line = re.sub(r"(?<=\d),(?=\d{3}\b)", "", line)
        for tok in TOKEN.findall(line):
            tok = tok.strip(".:/-_")
            if not re.search(r"\d", tok):
                continue
            m = PLAIN_NUMBER.match(tok)
            # "180ms" -> "180"; leave identifiers like "v1.2" or "02:14" whole
            if m and re.fullmatch(r"-?\d+(?:\.\d+)?[A-Za-z%]*", tok):
                tok = m.group(0)
            if tok not in found:
                found.append(tok)
    return found


def count_words(text, vocab):
    words = re.findall(r"[a-z']+", text.lower().replace("\u2019", "'"))
    n = 0
    for w in words:
        bare = w.replace("'", "")
        if bare in vocab or ("not" in vocab and w.endswith("n't")):
            n += 1
    return n


def compare(source, output):
    findings = []
    src_prose, _, _ = split_protected(source)
    out_prose, out_protected, closed = split_protected(output)
    if not closed:
        findings.append(("error", "FENCE_UNCLOSED", "a code fence in the output never closes"))

    flat_source = norm(source)
    snippets = [norm(s) for s in out_protected] + [norm(q) for q in QUOTE.findall(out_prose)]
    for s in snippets:
        if s and s not in flat_source:
            findings.append(("error", "PROTECTED_MISMATCH", s))

    src_vals, out_vals = values(source), values(output)
    for v in values(out_prose):
        if v not in src_vals:
            findings.append(("error", "VALUE_ADDED", v))
    for v in values(src_prose):
        if v not in out_vals:
            findings.append(("warning", "VALUE_MISSING", v))

    for code, vocab in (("NEGATION_DROP", NEGATIONS), ("HEDGE_DROP", HEDGES)):
        a, b = count_words(src_prose, vocab), count_words(out_prose, vocab)
        if b < a:
            findings.append(("warning", code, f"source {a}, output {b}"))
    return findings


def main(argv):
    args = [a for a in argv if a != "--json"]
    if len(args) != 2:
        print("usage: acl_check.py SOURCE OUTPUT [--json]", file=sys.stderr)
        return 2
    try:
        source, output = (open(p, encoding="utf-8").read() for p in args)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"cannot read input: {exc}", file=sys.stderr)
        return 2
    findings = compare(source, output)
    if "--json" in argv:
        print(json.dumps([{"level": l, "code": c, "detail": d} for l, c, d in findings]
                         + [{"level": "info", "code": "MEANING", "detail": "UNASSESSED"}], indent=2))
    else:
        for level, code, detail in findings:
            print(f"{level} {code} {detail}")
        print("meaning UNASSESSED")
    return 1 if any(f[0] == "error" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
