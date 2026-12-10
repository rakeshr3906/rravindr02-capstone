# Editorial review: `output/release-notes-2.5.0.md`

Reviewed against `style-guide/style-guide.md` and `samples/normalized/release-2.5.0.input.json`.

| Result | Value |
|---|---|
| Verdict | **PASS** |
| Quality score | **100/100** |
| Errors | 0 |
| Warnings | 0 |

No automated findings.

## Reviewer checklist (manual)

Automation cannot judge these. A human must tick them before publishing.

- [ ] Each item is factually correct against the ticket.
- [ ] Highlights name the most important changes for customers.
- [ ] Each fix describes a symptom the customer would recognize.
- [ ] Workarounds are accurate and tested.
- [ ] Upgrade notes list every customer action, with dates.
- [ ] Tone is neutral and professional.

## Editor's notes (pass 2: editorial judgment)

**Recommendation: publish after one fix.**

| # | Item | Observation | Rule | Action |
|---|------|-------------|------|--------|
| 1 | SPIM-210 v1 API deprecation | The note refers to a migration guide "in the help center" but gives no link. | Manual: completeness | Add the guide link (use the documentation URL once it exists). |
| 2 | SPIM-207 CSV import fix | The first sentence is 28 words, which is close to the 30-word limit. | R10 | Consider: "Fixed an issue where importing a CSV file saved from Excel failed with an "Invalid file" message if part names contained accented letters." Then name the encoding in the second sentence. |
| 3 | SPIM-203 Faster dashboard | The load times come from a test environment. The note says "in our tests" and that results depend on catalog size, which is correct. | Manual: claims | None. |
| 4 | SPIM-206 and Highlights | The note closes the Known issue SPIM-112 from 2.4.0 and says so in Highlights. | Manual: consistency | None. Good cross-release continuity. |
