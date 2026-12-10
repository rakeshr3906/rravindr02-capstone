# Editorial review: `output/release-notes-2.4.0.md`

Reviewed against `style-guide/style-guide.md` and `samples/normalized/release-2.4.0.input.json`.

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

**Recommendation: publish after fixes.** The automated score is 100/100, but three items need an owner's confirmation.

| # | Item | Observation | Rule | Action |
|---|------|-------------|------|--------|
| 1 | SPIM-109 Bulk edit of reorder points | The ticket description is empty. The note repeats only what the title implies. | Manual: factual accuracy | Ask the ticket owner what can be edited in bulk and where (menu path). |
| 2 | SPIM-105 Transfer fix | The ticket says the stock level "was counted twice". The note says the warehouse "counted a transfer twice". This is an interpretation. | Manual: factual accuracy, R08 | Confirm the customer-visible symptom with the engineer. |
| 3 | Highlights | The only Critical-priority ticket (SPIM-105) is not mentioned in Highlights. | Manual: highlights | Consider adding: "This release also fixes a problem that could double-count stock after warehouse transfers." |
| 4 | SPIM-103 Faster stock search | The 0.9 and 4.1 second figures come from an internal test. | Manual: claims | Confirm that the figures can be published and are described correctly. |
| 5 | SPIM-113 API tokens | The ticket type is Improvement, but the label says breaking change. The note correctly sits under Upgrade notes with an ISO date. | R03, R19 | None. Keep as is. |
