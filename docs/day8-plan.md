# Day 8 plan: deck and demo video

## 3-slide deck
**Slide 1. Problem and project**
- Problem: release notes are slow, inconsistent, and risky (leaks, omissions, jargon). Affects technical writers, reviewers, and product owners.
- Project: Jira export in, customer-facing `.md` release note out, plus an editorial review report.
- "Good" looks like: every customer-facing ticket included, nothing internal or unreleased, score 85 or higher with zero errors.

**Slide 2. Demo video** (2 minutes or less, embedded or linked)

**Slide 3. Workshop learnings and repo**
- Skills (generator, reviewer), prompt rules, scripts around the model, validation score, human-in-the-loop checks.
- Link to the GitHub repository.

## 2-minute video script (with on-screen captions)
| Time | Show | Caption or narration |
|------|------|----------------------|
| 0:00 to 0:15 | Slide of the flow, then the synthetic Jira JSON | "Input: a synthetic Jira export with 14 tickets. Some are internal, a duplicate, or unreleased." |
| 0:15 to 0:35 | Run `jira_to_input.py` | "Step 1 filters: 10 included, 4 excluded, 1 flagged for a thin description." |
| 0:35 to 1:05 | Ask Claude to use the generator skill; show the `.md` | "Step 2: Claude rewrites developer language into customer language." Show the before/after of SPIM-104. |
| 1:05 to 1:35 | Run `style_check.py` on the 2.4.0 note and on the legacy draft | "Step 3: the review checks 23 rules. The clean note scores 100. The flawed draft scores 0." |
| 1:35 to 1:50 | Show the editor's notes | "A human still confirms facts and approves." |
| 1:50 to 2:00 | Recommendation slide | "Recommendation: continue, with a real-team pilot." |

**Before recording:** only synthetic data on screen, clear browser tabs and notifications, no personal paths or usernames visible in the terminal, and no third-party logos or music.
