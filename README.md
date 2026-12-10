# Jira-to-release-note automation with editorial review

Capstone proof of concept. **Track:** Documentation Process Improvements.

> All data is synthetic. The product, tickets, and style guide are fictional and created for this demo. No real system, company, or customer is involved.

## Problem and scope
Release notes are slow to write and easy to get wrong. This project automates the flow:

```
Jira export (JSON) -> normalize/filter -> draft release note (.md) -> editorial review vs style guide -> report
```

Scope, users, exclusions, and success criteria are in [`docs/charter.md`](docs/charter.md).

## What is in the repo
| Path | Purpose |
|------|---------|
| `samples/jira/` | Two synthetic Jira exports (releases 2.4.0 and 2.5.0) |
| `samples/normalized/` | Filtered and categorized input (output of step 1) |
| `samples/drafts/legacy-draft-2.3.0.md` | Deliberately flawed draft to test the reviewer |
| `style-guide/style-guide.md` | Sample style guide with rule IDs R01 to R23 |
| `skills/release-note-generator/` | Claude skill: normalized input to release note |
| `skills/release-note-reviewer/` | Claude skill: editorial review (rules plus judgment) |
| `scripts/jira_to_input.py` | Step 1: filter and categorize tickets |
| `scripts/style_check.py` | Step 3: rule-based review, score, and report |
| `output/` | Generated release notes (`release-notes-*.md`) and reviews (`review-*.md`) |
| `docs/` | Charter, decisions, validation notes, recommendation |

## How to run it (about 5 minutes)
Requires Python 3.8 or later. No packages to install.

**1. Normalize the Jira export**
```bash
python3 -I scripts/jira_to_input.py samples/jira/release-2.4.0-jira-export.json -o samples/normalized/release-2.4.0.input.json
```
Prints how many tickets were included, excluded, and flagged.

**2. Generate the release note with Claude**
Open this folder in Claude (for example Claude Code) and ask:
> Use the release-note-generator skill to write the release note for `samples/normalized/release-2.4.0.input.json`.

Claude writes `output/release-notes-2.4.0.md`. Ready-made results for both releases are already in `output/`.

**3. Review it against the style guide**
```bash
python3 -I scripts/style_check.py output/release-notes-2.4.0.md --input samples/normalized/release-2.4.0.input.json -o output/review-2.4.0.md
```
Then ask Claude to apply the `release-note-reviewer` skill for the editor's notes.

**Try the failure case**
```bash
python3 -I scripts/style_check.py samples/drafts/legacy-draft-2.3.0.md -o output/review-legacy-2.3.0.md
```

Repeat with `2.5.0` for the second sample.

## Before and after
| Jira ticket (input) | Release note (output) |
|---|---|
| `SPIM-104` "NPE on PO save when supplier contact is null". Description mentions `PurchaseOrderService` | "Fixed an issue where saving a purchase order failed with the message "Something went wrong" and lost your edits if the supplier had no contact person." |
| `SPIM-103` "Added composite index on parts(...)... p95 search latency dropped from 4.1s to 0.9s" | "Searching for spare parts is faster. ... 95 percent of searches finished within 0.9 seconds, down from 4.1 seconds." |
| `SPIM-107` Refactor inventory service (`internal-only`) | Not in the note (excluded) |
| `SPIM-111` Dark mode (In Progress) | Not in the note (unreleased) |

## Results
| Input | Included / excluded / flagged | Review result |
|---|---|---|
| Release 2.4.0 | 10 / 4 / 1 | 100/100, 0 errors, publish after 3 owner confirmations |
| Release 2.5.0 | 10 / 3 / 0 | 100/100, 0 errors, publish after adding a link |
| Legacy draft 2.3.0 | not applicable | 0/100, 20 errors, FAIL (all planted problems caught) |

Details: [`docs/validation-notes.md`](docs/validation-notes.md).

## What is automated and what is not
Automated: ticket filtering, first draft, 23 rule checks, completeness and leak check, score. **Human required:** fact checking, resolving flagged tickets, tone, and approval to publish.

## Known limitations
- Input is a JSON export, not a live Jira connection.
- A score of 100 means no rule violations, not that the note is correct.
- AI-written wording varies between runs.
- Rules are patterns, so they can miss subtle problems or flag acceptable usage.

## How workshop learnings were applied
| Technique | Where |
|-----------|-------|
| Skills | `skills/release-note-generator`, `skills/release-note-reviewer` |
| Prompt design with explicit hard rules | Generator skill: "do not invent", approved terms, ordering |
| Deterministic scripts around the model | `jira_to_input.py`, `style_check.py` |
| Validation and a quality score | `style_check.py`, `output/review-*.md` |
| Human in the loop | Flags, reviewer checklist, editor's notes |
| MCP server (planned next step) | Read-only Jira connection, see `docs/recommendation.md` |

## Recommendation
**Continue.** See [`docs/recommendation.md`](docs/recommendation.md).

## Still to add before Day 8
- 3-slide deck committed to this repository (see `docs/day8-plan.md`).
- 2-minute demo video, or a stable link to it.

## Atlassian Jira MCP

The read-only Jira MCP server connects this project to Atlassian project `CP`.

1. Create an Atlassian API token at `https://id.atlassian.com/manage-profile/security/api-tokens`.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Open this repository in VS Code. Start `atlassian-jira-release-notes` from the MCP server list and enter the Atlassian account email and API token when prompted.

Available tools:
- `search_issues`: search Jira with JQL
- `get_issue`: fetch one issue
- `list_fix_versions`: list versions for the project
- `normalize_for_release_notes`: apply this repository's inclusion, exclusion, and human-review rules

Example JQL:
```text
project = CP AND fixVersion = "Release 1.0"
```
