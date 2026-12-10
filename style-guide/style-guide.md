# Release Note Style Guide (sample)

> **Synthetic guide written for a capstone demo.** It is a generic style guide, not taken from any organization. Rule IDs (R01, R02, and so on) are used by the automated checker in `scripts/style_check.py`.

**Audience:** Customers who use a spare parts inventory product: stock managers, warehouse staff, purchasers, and administrators. They are not developers.

## 1. Structure

| ID | Rule | Severity |
|----|------|----------|
| R01 | The title is one H1 in the form `# <Product name> X.Y.Z release notes`. Use sentence case for "release notes". | Error |
| R02 | The line after the title is `**Release date:** YYYY-MM-DD` (ISO format). | Error |
| R03 | Use only these H2 sections, in this order, and omit a section that has no items (except Known issues): **Highlights**, **New features**, **Improvements**, **Fixed issues**, **Upgrade notes**, **Known issues**. | Error |
| R04 | **Highlights** and **Known issues** are always present. If there are no known issues, write "No known issues." | Error |
| R05 | Headings use sentence case. Capitalize only the first word and proper nouns. | Warning |
| R06 | Each list item ends with its ticket reference in parentheses, for example `(SPIM-101)`. Ticket keys appear nowhere else. | Warning |

## 2. Writing items

| ID | Rule | Severity |
|----|------|----------|
| R07 | New features and Improvements start with a bold lead-in of two to six words that ends with a period, followed by one or two sentences. | Warning |
| R08 | Fixed issues start with "Fixed" and describe the symptom the customer saw, not the cause in the code. | Warning |
| R09 | Keep each item to two sentences or fewer. | Warning |
| R10 | Keep each sentence to 30 words or fewer. | Warning |
| R11 | Address the reader as "you". Do not write "the user" or "users". | Warning |
| R12 | Use active voice. Avoid "was fixed", "has been added", and similar. | Warning |
| R13 | Do not use contractions (write "do not", not "don't"). | Warning |
| R14 | Do not use exclamation marks. | Error |

## 3. Words and terminology

| ID | Rule | Severity |
|----|------|----------|
| R15 | Do not use internal or developer jargon: NPE, null pointer, stack trace, sprint, tech debt, refactor, hotfix, backend, DB, index, latency, p95. Describe the effect on the customer instead. | Error |
| R16 | Avoid filler and hype: utilize, leverage, simply, just, easy, easily, seamless, seamlessly, robust, blazing, "please note", etc., and/or. | Warning |
| R17 | Use the approved terms below. | Warning |
| R18 | Do not make vague promises: "coming soon", "in a future release", "stay tuned", "will be available". A deprecation notice may name a specific version. | Error |
| R19 | Write dates in ISO format (YYYY-MM-DD). Do not use 12/03/2026 or "March 12". | Warning |

**Approved terms (R17)**

| Use | Do not use |
|-----|-----------|
| spare part | SKU, item code, product (when meaning a spare part) |
| part number | SKU number, item no. |
| stock level | inventory count, stock count |
| warehouse | WH, depot |
| purchase order | PO (write "purchase order") |
| quantity | qty |

## 4. Public safety

| ID | Rule | Severity |
|----|------|----------|
| R20 | Do not include email addresses, internal host names, or URLs other than `example.com`. | Error |
| R21 | Do not mention unreleased, planned, or roadmap features. | Error |

## 5. Source accuracy (checked against the Jira export)

| ID | Rule | Severity |
|----|------|----------|
| R22 | Every ticket that is Done and customer-facing in the Jira export appears in the notes. Known-issue tickets appear under Known issues. | Error |
| R23 | No ticket that is internal-only, a duplicate, "Won't Do", or not Done appears in the notes. | Error |

## 6. Manual review checklist (automation cannot judge these)

- [ ] Each item is factually correct against the ticket and, if needed, the engineer.
- [ ] The Highlights summary names the most important changes for this audience.
- [ ] Each fix describes a symptom the customer would recognize.
- [ ] Workarounds are accurate and tested.
- [ ] Upgrade notes include every action the customer must take, with dates.
- [ ] Tone is neutral and professional.
