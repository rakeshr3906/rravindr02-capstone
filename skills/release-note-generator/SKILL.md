---
name: release-note-generator
description: Turns a normalized Jira input (JSON) into a customer-facing release note in Markdown that follows style-guide/style-guide.md. Use when asked to draft release notes from Jira tickets.
---

# Release note generator

## Inputs
- A normalized input file from `scripts/jira_to_input.py` (for example `samples/normalized/release-2.4.0.input.json`).
- `style-guide/style-guide.md` (read it first).

## Steps
1. Read the style guide fully.
2. Read the normalized input. Write notes **only** for tickets in `included`. Never mention anything in `excluded`.
3. For tickets in `flags` (thin description), do not guess. Write only what the ticket supports, and add the ticket to a "Needs human input" list in your reply to the user (not in the release note).
4. If a ticket has `release_note_field`, use it as the basis for the wording and adjust only for style.
5. Write the note in this order, omitting empty sections except Highlights and Known issues:
   - `# <Product> <version> release notes`
   - `**Release date:** <ISO date>`
   - `## Highlights` (two or three sentences on the biggest customer benefits)
   - `## New features` and `## Improvements`: `- **Lead-in.** One or two sentences. (KEY)`
   - `## Fixed issues`: `- Fixed an issue where <symptom the customer saw>. (KEY)`
   - `## Upgrade notes`: actions the customer must take, with ISO dates
   - `## Known issues`: symptom and workaround, or "No known issues."
6. Rewrite developer language into customer language. Explain the benefit, not the implementation. Remove cause-in-code details, internal class names, and performance internals. Keep measured results only if the ticket states them, and say they depend on conditions when the ticket says so.
7. Save to `output/release-notes-<version>.md`.

## Hard rules
- Do not invent features, numbers, dates, or workarounds that are not in the ticket.
- Use the approved terms in the style guide.
- Do not mention unreleased or planned work.
- Use "you" for the reader. No contractions. No exclamation marks.

## After writing
Run `python3 -I scripts/style_check.py output/release-notes-<version>.md --input <normalized input> -o output/review-<version>.md` and fix every error before handing over.
