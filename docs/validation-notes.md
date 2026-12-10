# Validation notes

All inputs are synthetic. Results below were produced by running the scripts in this repository.

## Test set
| Input | Purpose | Result |
|-------|---------|--------|
| `samples/jira/release-2.4.0-jira-export.json` (14 tickets) | Messy release: internal tasks, a duplicate, an unreleased ticket, an empty description, a known issue, a breaking change | 10 included, 4 excluded, 1 flagged. Note scored 100/100, 0 errors |
| `samples/jira/release-2.5.0-jira-export.json` (13 tickets) | Release with a Won't Do ticket, a release-note field, a deprecation, a known issue, and a fix for a prior known issue | 10 included, 3 excluded, 0 flagged. Note scored 100/100, 0 errors |
| `samples/drafts/legacy-draft-2.3.0.md` | Flawed human draft to test the reviewer | 20 errors, 24 warnings, score 0, verdict FAIL. Every planted problem was caught |
| Sabotaged copy of 2.4.0 (one ticket removed, one unreleased ticket added) | Test source-accuracy rules | R22 (missing ticket) and R23 (leaked unreleased ticket) both fired |

## What worked
- Deterministic filtering removed all internal-only, duplicate, Won't Do, and not-Done tickets, including a ticket that described an unreleased feature.
- Cross-checking the note against the Jira input (R22, R23) is the strongest control. It catches omissions and leaks that a style check alone would miss.
- Separating pass 1 (rules) from pass 2 (judgment) kept the score objective and made the editor's notes about facts and tone.
- The thin-description flag (SPIM-109) stopped the generator from inventing detail, and pass 2 turned it into a question for the owner.

## What failed or needed fixing
- **False positive:** the checker first read `EAN-13` (a barcode format) as a Jira key. Fixed by limiting ticket keys to the project prefix.
- **False positive:** items with a bold lead-in were counted as having one extra sentence in Upgrade notes and Known issues. Fixed by detecting the lead-in in every section.
- **Interpretation risk:** for SPIM-105 the ticket was ambiguous, and the draft chose one reading. The editor's notes flag it for confirmation. Generation can still sound confident when the source is unclear.

## Where the solution can fail
- Jira data is wrong, vague, or missing: the note will be too, and rules cannot detect an incorrect fact.
- Rules are pattern-based. They miss subtle passive voice, unclear wording, and tone problems, and they can flag acceptable usage (for example "index" in a non-technical sense).
- Labels drive categorization. If a team labels tickets differently, tickets can be misplaced or excluded.
- The generation step uses an AI model, so output wording can vary between runs. It is not byte-for-byte reproducible.
- Score weights (10 per error, 3 per warning) are a design choice, not a measured quality metric.

## Risks
- Over-trusting a score of 100. It means "no rule violations", not "correct".
- Performance claims (for example load times) must be confirmed before publishing.

## Open questions
- Should known issues that are fixed in a later release be linked across notes automatically?
- Which ticket fields would a real team add (customer impact, docs link) to reduce interpretation?
- Is a weighted score useful to reviewers, or is the findings list enough?

## What is automated and what is not
| Automated | Needs a human |
|-----------|---------------|
| Ticket filtering and categorization | Confirming facts against engineers |
| First draft in customer language | Resolving flagged and ambiguous tickets |
| 23 rule checks and score | Highlights, tone, and workaround accuracy |
| Completeness and leak check | Final approval to publish |
