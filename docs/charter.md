# Project charter

**Track:** Documentation Process Improvements (AI automation to improve the documentation process)
**Project:** Jira-to-release-note automation with a built-in editorial quality gate

## Problem statement
Writing release notes for a software product is slow and inconsistent. A writer reads dozens of tickets, filters out internal work, rewrites developer language for customers, and then checks the result against a style guide. Steps are repeated every release, quality varies, and mistakes (a leaked unreleased feature, a missing fix, internal jargon) reach customers.

## Users
- **Technical writers** who produce release notes (primary).
- **Reviewers and editors** who check notes before publishing.
- **Product and engineering owners** who confirm facts.

## Input sources
- A Jira export (JSON, in Jira REST format) for one release: key, type, summary, description, status, resolution, labels, components, fix version, and an optional release-note field.
- A release-note style guide in Markdown.
- All data in this repository is **synthetic**. No real system is connected.

## Expected output
1. A normalized input file (what is included, what is excluded and why, what is flagged).
2. A customer-facing release note in Markdown (`.md`).
3. A review report: verdict, quality score (0 to 100), rule-by-rule findings, a manual reviewer checklist, and editor's notes.

## Process steps and automation level
| Step | Who does it |
|------|-------------|
| Filter and categorize tickets | Script (`jira_to_input.py`), fully automated |
| Rewrite into customer language | Claude, using the `release-note-generator` skill |
| Rule-based style and source-accuracy check | Script (`style_check.py`), fully automated |
| Editorial judgment (facts, tone, highlights) | Claude suggests (`release-note-reviewer` skill), a human decides |
| Final fact check and approval | **Human** |

## Exclusions
- No live Jira connection, no publishing to a website or help center.
- No other document types (user guides, API docs, and so on).
- No general document-intelligence platform. The review step only serves release notes. Broader pre-review and conversion ideas belong to the Document Intelligence Platform track and are out of scope.
- No real company data, branding, or internal style guide.

## Success criteria
- Runs end to end on at least two realistic inputs (releases 2.4.0 and 2.5.0).
- Excludes 100 percent of internal-only, duplicate, Won't Do, and not-Done tickets from the notes.
- Includes 100 percent of customer-facing Done tickets and known issues.
- Generated notes score 85 or higher with zero errors in the automated review.
- The reviewer catches the planted problems in a flawed legacy draft.
- A person can reproduce the demo from the README in under 10 minutes.
