# Editorial review: `samples/drafts/legacy-draft-2.3.0.md`

Reviewed against `style-guide/style-guide.md`.

| Result | Value |
|---|---|
| Verdict | **FAIL** |
| Quality score | **0/100** |
| Errors | 20 |
| Warnings | 24 |

## Findings

| Rule | Severity | Line | Finding |
|---|---|---|---|
| R01 | Error | 1 | Title must match '# <Product name> X.Y.Z release notes' (sentence case). |
| R04 | Error | 1 | Required section 'Highlights' is missing. |
| R04 | Error | 1 | Required section 'Known issues' is missing. |
| R02 | Error | 2 | Line after the title must be '**Release date:** YYYY-MM-DD'. |
| R03 | Error | 5 | Section 'What's New!' is not an approved section. |
| R14 | Error | 8 | Exclamation mark. |
| R20 | Error | 8 | Email address in release note. |
| R03 | Error | 10 | Section 'Bug Fixes' is not an approved section. |
| R15 | Error | 12 | Internal jargon 'NPE'. Describe the customer effect instead. |
| R15 | Error | 12 | Internal jargon 'stack trace'. Describe the customer effect instead. |
| R15 | Error | 12 | Internal jargon 'null pointer'. Describe the customer effect instead. |
| R15 | Error | 12 | Internal jargon 'backend'. Describe the customer effect instead. |
| R15 | Error | 12 | Internal jargon 'refactor'. Describe the customer effect instead. |
| R03 | Error | 15 | Section 'misc' is not an approved section. |
| R15 | Error | 17 | Internal jargon 'DB'. Describe the customer effect instead. |
| R15 | Error | 17 | Internal jargon 'index'. Describe the customer effect instead. |
| R15 | Error | 17 | Internal jargon 'p95'. Describe the customer effect instead. |
| R15 | Error | 17 | Internal jargon 'latency'. Describe the customer effect instead. |
| R18 | Error | 18 | Vague future promise 'coming soon'. |
| R21 | Error | 18 | Mentions roadmap or planned work. |
| R19 | Warning | 3 | Date is not in ISO format (YYYY-MM-DD). |
| R05 | Warning | 5 | Heading 'What's New!' is not sentence case. |
| R06 | Warning | 7 | Ticket key SPIM-91 appears outside a list item reference. |
| R10 | Warning | 7 | Sentence has 45 words (maximum 30): 'SPIM-91: We've added the ability to utilize barcod...' |
| R11 | Warning | 7 | Use 'you' instead of 'users'. |
| R12 | Warning | 7 | Possible passive voice: 'was designed'. |
| R13 | Warning | 7 | Contraction 'We've'. Write it out. |
| R16 | Warning | 7 | Filler or hype word 'utilize'. |
| R16 | Warning | 7 | Filler or hype word 'seamless'. |
| R17 | Warning | 7 | Use 'spare part / part number' instead of 'SKU'. |
| R17 | Warning | 7 | Use 'warehouse' instead of 'depots'. |
| R11 | Warning | 8 | Use 'you' instead of 'Users'. |
| R16 | Warning | 8 | Filler or hype word 'easily'. |
| R17 | Warning | 8 | Use 'quantity' instead of 'qty'. |
| R05 | Warning | 10 | Heading 'Bug Fixes' is not sentence case. |
| R09 | Warning | 12 | Item has 4 sentences (maximum 2). |
| R12 | Warning | 12 | Possible passive voice: 'was fixed'. |
| R16 | Warning | 12 | Filler or hype word 'Please note'. |
| R16 | Warning | 12 | Filler or hype word 'etc.'. |
| R17 | Warning | 12 | Use 'stock level' instead of 'inventory count'. |
| R17 | Warning | 12 | Use 'purchase order' instead of 'PO'. |
| R06 | Warning | 13 | Ticket key SPIM-93 appears outside a list item reference. |
| R13 | Warning | 13 | Contraction 'weren't'. Write it out. |
| R17 | Warning | 13 | Use 'warehouse' instead of 'WH'. |

## Reviewer checklist (manual)

Automation cannot judge these. A human must tick them before publishing.

- [ ] Each item is factually correct against the ticket.
- [ ] Highlights name the most important changes for customers.
- [ ] Each fix describes a symptom the customer would recognize.
- [ ] Workarounds are accurate and tested.
- [ ] Upgrade notes list every customer action, with dates.
- [ ] Tone is neutral and professional.
