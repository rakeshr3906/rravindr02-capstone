# Decisions and assumptions

| # | Decision | Reason |
|---|----------|--------|
| D1 | Track is Documentation Process Improvements. The deliverable is a process automation (Jira to release note to quality gate). | Assigned track. The review step is limited to release notes so the project does not become a Document Intelligence Platform. |
| D2 | Jira input is a **synthetic Jira-format JSON export**, not a live Jira. | Capstone guidelines forbid showing ticketing systems or internal data, and the demo is published publicly. |
| D3 | The style guide is a **generic sample** written for this project. | An internal style guide is confidential. The rules are still checkable and realistic. |
| D4 | The product is fictional ("Spare Parts Inventory Manager", key `SPIM`). | Keep the project generic and public-safe. |
| D5 | Filtering and review rules are deterministic scripts. Rewriting is done by Claude with a skill. | Rules should be repeatable. Language rewriting is where AI adds value. |
| D6 | Score = 100 minus 10 per error and 3 per warning. | Simple and transparent. Not a validated quality metric. |
| D7 | Tickets with a thin description are flagged, not guessed. | Avoid invented facts. |

**Assumption:** a real team would map its own labels (internal-only, known-issue, breaking-change, deprecation) to the same categories.
