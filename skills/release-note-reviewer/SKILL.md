---
name: release-note-reviewer
description: Performs an editorial review of a release note (.md) against style-guide/style-guide.md and, when available, the normalized Jira input. Use when asked to review, edit, or quality-check release notes.
---

# Release note reviewer

## Two passes
**Pass 1: automated (deterministic).** Run:
`python3 -I scripts/style_check.py <note.md> [--input <normalized input>] -o <review.md>`
This checks rules R01 to R23 and produces a verdict, a score, and a findings table.

**Pass 2: editorial judgment (you).** Read the note and the style guide and look for what regex cannot catch:
- Facts that do not match the ticket text.
- Fixes that describe the cause instead of the symptom.
- Vague or missing workarounds.
- A Highlights paragraph that misses the main customer benefit.
- Tone problems and unclear wording.

## Output
Append a section "## Editor's notes" to the review file with:
1. A short list of suggested rewrites (original, suggestion, rule ID).
2. Questions for the ticket owner.
3. A recommendation: publish, publish after fixes, or send back.

## Rules for you
- Cite the rule ID for every suggestion.
- Do not change meaning. If unsure, ask a question instead of rewriting.
- Do not apply fixes to the note unless asked. Suggest them.
