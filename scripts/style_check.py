#!/usr/bin/env python3
"""Rule-based editorial review of a release note (.md) against style-guide/style-guide.md.

Usage:
  python3 -I scripts/style_check.py output/release-notes-2.4.0.md \
      --input samples/normalized/release-2.4.0.input.json -o output/review-2.4.0.md

--input is optional. When given, rules R22/R23 (source accuracy) are checked against
the normalized Jira input. Exit code: 0 = no errors, 1 = at least one error.
Score = 100 - 10 per error - 3 per warning (floor 0).
"""
import argparse
import json
import re
import sys

ALLOWED = ["Highlights", "New features", "Improvements", "Fixed issues", "Upgrade notes", "Known issues"]
REQUIRED = ["Highlights", "Known issues"]
JARGON = r"\b(NPE|null pointer|stack trace|sprints?|tech debt|refactor\w*|hotfix\w*|backend|DB|index|indexes|latency|p95)\b"
FILLER = r"\b(utili[sz]e[sd]?|leverag\w+|simply|just|easy|easily|seamless\w*|robust|blazing)\b|please note|\betc\.?|and/or"
TERMS = [(r"\b(SKUs?|item codes?)\b", "spare part / part number"),
         (r"\b(inventory counts?|stock counts?)\b", "stock level"),
         (r"\b(WH|depots?)\b", "warehouse"),
         (r"\bPOs?\b", "purchase order"),
         (r"\bqty\b", "quantity")]
VAGUE = r"\b(coming soon|in a future (release|version)|stay tuned|will be (added|available))\b"
CONTRACTION = r"\b\w+n't\b|\b(it|that|there|we|you|they|here)'(s|re|ll|ve|d)\b"
PASSIVE = r"\b(was|were|been|is being|are being)\s+(fixed|added|resolved|improved|changed|updated|removed|corrected|\w+ed)\b"
USERWORD = r"\b(the user|users|end users)\b"
KEY = r"\bSPIM-\d+\b"  # overridden by --project
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z*])")

findings = []  # (rule, severity, line, message)


def add(rule, sev, line, msg):
    findings.append((rule, sev, line, msg))


def strip_md(t):
    t = re.sub(r"`[^`]*`", "X", t)           # inline code
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)  # bold
    return t


def sentences(text):
    text = re.sub(r"\(" + KEY + r"\)\s*$", "", text.strip())
    parts = [s for s in SENT_SPLIT.split(text) if s.strip()]
    return parts


def check(path, jira):
    lines = open(path, encoding="utf-8").read().splitlines()
    h1 = [(i + 1, l) for i, l in enumerate(lines) if re.match(r"^# [^#]", l)]
    if len(h1) != 1:
        add("R01", "Error", 1, f"Expected exactly one H1 title, found {len(h1)}.")
    elif not re.match(r"^# .+ \d+\.\d+\.\d+ release notes$", h1[0][1]):
        add("R01", "Error", h1[0][0], "Title must match '# <Product name> X.Y.Z release notes' (sentence case).")

    start = h1[0][0] if h1 else 1
    nxt = next((l for l in lines[start:] if l.strip()), "")
    if not re.match(r"^\*\*Release date:\*\* \d{4}-\d{2}-\d{2}$", nxt):
        add("R02", "Error", start + 1, "Line after the title must be '**Release date:** YYYY-MM-DD'.")

    h2 = [(i + 1, l[3:].strip()) for i, l in enumerate(lines) if l.startswith("## ")]
    names = [n for _, n in h2]
    for ln, n in h2:
        if n not in ALLOWED:
            add("R03", "Error", ln, f"Section '{n}' is not an approved section.")
        words = n.split()
        if any(w[0].isupper() and not w.isupper() for w in words[1:]):
            add("R05", "Warning", ln, f"Heading '{n}' is not sentence case.")
    known = [n for n in names if n in ALLOWED]
    if known != sorted(known, key=ALLOWED.index):
        add("R03", "Error", h2[0][0] if h2 else 1, "Sections are not in the required order.")
    for r in REQUIRED:
        if r not in names:
            add("R04", "Error", 1, f"Required section '{r}' is missing.")

    section = None
    seen_keys = set()
    # empty section check
    for idx, (ln, n) in enumerate(h2):
        end = h2[idx + 1][0] - 1 if idx + 1 < len(h2) else len(lines)
        body = [l for l in lines[ln:end] if l.strip()]
        if not body:
            add("R03", "Warning", ln, f"Section '{n}' is empty. Omit it or add content.")

    for i, raw in enumerate(lines, 1):
        if raw.startswith("## "):
            section = raw[3:].strip()
            continue
        if not raw.strip() or raw.startswith("#"):
            continue
        is_item = raw.startswith("- ")
        text = raw[2:] if is_item else raw
        if i <= start + 1 and not is_item:
            if raw.startswith("**Release date:**"):
                continue
        plain = strip_md(text)

        # R06 ticket refs
        keys = re.findall(KEY, text)
        trailing = re.search(r"\((" + KEY + r"(?:, " + KEY + r")*)\)\s*$", text)
        if is_item and section in ("New features", "Improvements", "Fixed issues", "Upgrade notes", "Known issues"):
            if not trailing:
                add("R06", "Warning", i, "Item does not end with a ticket reference in parentheses.")
            body_keys = [k for k in keys if not trailing or k not in trailing.group(1)]
            if body_keys:
                add("R06", "Warning", i, f"Ticket key {body_keys[0]} appears in the body text.")
            seen_keys.update(keys)
        elif keys:
            add("R06", "Warning", i, f"Ticket key {keys[0]} appears outside a list item reference.")

        body_for_sent = re.sub(r"\(" + KEY + r"(?:, " + KEY + r")*\)\s*$", "", plain).strip()

        # R07 / R08 item form
        if is_item and section in ("New features", "Improvements") and not re.match(r"^\*\*[^*]+\.\*\*\s", text):
            add("R07", "Warning", i, "Item should start with a bold lead-in that ends with a period.")
        if is_item and section in ("New features", "Improvements"):
            m = re.match(r"^\*\*([^*]+)\.\*\*", text)
            if m and not 2 <= len(m.group(1).split()) <= 6:
                add("R07", "Warning", i, f"Lead-in '{m.group(1)}' should be 2 to 6 words.")
        if is_item and section == "Fixed issues" and not body_for_sent.startswith("Fixed "):
            add("R08", "Warning", i, "Fixed-issue items must start with 'Fixed'.")

        # R09 / R10 length
        sents = sentences(plain)
        lead = re.match(r"^([^.]+)\.\s", plain) if (is_item and re.match(r"^\*\*[^*]+\.\*\*\s", text)) else None
        n_sent = len(sents) - (1 if lead else 0)
        if is_item and n_sent > 2:
            add("R09", "Warning", i, f"Item has {n_sent} sentences (maximum 2).")
        for s in sents:
            w = len(s.split())
            if w > 30:
                add("R10", "Warning", i, f"Sentence has {w} words (maximum 30): '{s[:50]}...'")

        # word-level rules
        for pat, rule, sev, msg in [
            (USERWORD, "R11", "Warning", "Use 'you' instead of '{0}'."),
            (PASSIVE, "R12", "Warning", "Possible passive voice: '{0}'."),
            (CONTRACTION, "R13", "Warning", "Contraction '{0}'. Write it out."),
            (JARGON, "R15", "Error", "Internal jargon '{0}'. Describe the customer effect instead."),
            (FILLER, "R16", "Warning", "Filler or hype word '{0}'."),
            (VAGUE, "R18", "Error", "Vague future promise '{0}'."),
        ]:
            for m in re.finditer(pat, plain, flags=re.I if rule not in ("R15",) else 0):
                add(rule, sev, i, msg.format(m.group(0)))
        if "!" in plain:
            add("R14", "Error", i, "Exclamation mark.")
        for pat, use in TERMS:
            for m in re.finditer(pat, plain, flags=re.I if "qty" in pat or "depot" in pat or "inventory" in pat else 0):
                add("R17", "Warning", i, f"Use '{use}' instead of '{m.group(0)}'.")
        if re.search(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b", plain) or re.search(
                r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2}\b", plain):
            add("R19", "Warning", i, "Date is not in ISO format (YYYY-MM-DD).")
        if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", plain):
            add("R20", "Error", i, "Email address in release note.")
        for m in re.finditer(r"https?://[^\s)]+", text):
            if "example.com" not in m.group(0):
                add("R20", "Error", i, f"URL '{m.group(0)}' is not on example.com.")
        if re.search(r"\b(roadmap|planned for|next year|Q[1-4] )", plain, flags=re.I):
            add("R21", "Error", i, "Mentions roadmap or planned work.")

    # R22/R23 source accuracy
    if jira:
        inc = {x["key"]: x for x in jira["included"]}
        exc = {x["key"]: x for x in jira["excluded"]}
        for k in inc:
            if k not in seen_keys:
                add("R22", "Error", 0, f"{k} ({inc[k]['category']}) is in the Jira input but missing from the notes.")
        for k in seen_keys:
            if k in exc:
                add("R23", "Error", 0, f"{k} must not appear: {exc[k]['reason']}.")
            elif k not in inc:
                add("R23", "Error", 0, f"{k} does not exist in the Jira input.")
        # category placement
        cat_to_sec = {"new_features": "New features", "improvements": "Improvements", "fixed_issues": "Fixed issues",
                      "upgrade_notes": "Upgrade notes", "known_issues": "Known issues"}
        sec = None
        placed = {}
        for l in lines:
            if l.startswith("## "):
                sec = l[3:].strip()
            for k in re.findall(KEY, l):
                if l.startswith("- "):
                    placed.setdefault(k, sec)
        for k, x in inc.items():
            if k in placed and placed[k] != cat_to_sec[x["category"]]:
                add("R22", "Warning", 0, f"{k} is under '{placed[k]}' but expected '{cat_to_sec[x['category']]}'.")


def report(path, jira_path):
    errs = [f for f in findings if f[1] == "Error"]
    warns = [f for f in findings if f[1] == "Warning"]
    score = max(0, 100 - 10 * len(errs) - 3 * len(warns))
    verdict = "PASS" if not errs and score >= 85 else ("PASS WITH FIXES" if not errs else "FAIL")
    o = [f"# Editorial review: `{path}`", "",
         "Reviewed against `style-guide/style-guide.md`" + (f" and `{jira_path}`." if jira_path else "."), "",
         "| Result | Value |", "|---|---|",
         f"| Verdict | **{verdict}** |", f"| Quality score | **{score}/100** |",
         f"| Errors | {len(errs)} |", f"| Warnings | {len(warns)} |", ""]
    if not findings:
        o += ["No automated findings.", ""]
    else:
        o += ["## Findings", "", "| Rule | Severity | Line | Finding |", "|---|---|---|---|"]
        for r, s, ln, m in sorted(findings, key=lambda f: (f[1] != "Error", f[2], f[0])):
            o.append(f"| {r} | {s} | {ln or '-'} | {m.replace('|', '/')} |")
        o.append("")
    o += ["## Reviewer checklist (manual)", "",
          "Automation cannot judge these. A human must tick them before publishing.", "",
          "- [ ] Each item is factually correct against the ticket.",
          "- [ ] Highlights name the most important changes for customers.",
          "- [ ] Each fix describes a symptom the customer would recognize.",
          "- [ ] Workarounds are accurate and tested.",
          "- [ ] Upgrade notes list every customer action, with dates.",
          "- [ ] Tone is neutral and professional.", ""]
    return "\n".join(o), len(errs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("note")
    ap.add_argument("--input")
    ap.add_argument("-o", "--output")
    ap.add_argument("--project", default="SPIM", help="Jira project key prefix (default SPIM)")
    a = ap.parse_args()
    global KEY
    KEY = r"\b" + re.escape(a.project) + r"-\d+\b"
    jira = json.load(open(a.input, encoding="utf-8")) if a.input else None
    check(a.note, jira)
    text, n_err = report(a.note, a.input)
    if a.output:
        open(a.output, "w", encoding="utf-8").write(text)
    else:
        print(text)
    print(f"{a.note}: {n_err} error(s), score line in report", file=sys.stderr)
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
