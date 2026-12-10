#!/usr/bin/env python3
"""Normalize a Jira JSON export into a structured release-note input.

Usage: python3 -I scripts/jira_to_input.py samples/jira/release-2.4.0-jira-export.json \
           -o samples/normalized/release-2.4.0.input.json

Rules (deterministic, no AI):
  * Include only tickets that are Done AND have no exclusion label.
  * Exclude: internal-only label, Duplicate / Won't Do resolutions, not-Done status.
  * Open tickets labelled known-issue go to the "known_issues" category.
  * Category comes from labels first (breaking-change, deprecation -> upgrade_notes),
    then from the issue type (Story -> new_features, Improvement -> improvements, Bug -> fixed_issues).
  * Tickets with a thin description (< 8 words) and no release-note field are flagged for a human.
"""
import argparse
import json
import sys

EXCLUDE_LABELS = {"internal-only"}
BAD_RESOLUTIONS = {"Duplicate", "Won't Do", "Cannot Reproduce"}
TYPE_MAP = {"Story": "new_features", "New Feature": "new_features",
            "Improvement": "improvements", "Bug": "fixed_issues"}
MIN_WORDS = 8


def classify(fields):
    """Return (category, exclusion_reason). Exactly one is not None."""
    labels = set(fields.get("labels") or [])
    status = (fields.get("status") or {}).get("name")
    resolution = (fields.get("resolution") or {}).get("name")
    if labels & EXCLUDE_LABELS:
        return None, "internal-only label"
    if resolution in BAD_RESOLUTIONS:
        return None, f"resolution is {resolution}"
    if "known-issue" in labels:
        return "known_issues", None
    if status != "Done":
        return None, f"status is {status}, not Done (unreleased)"
    if labels & {"breaking-change", "deprecation"}:
        return "upgrade_notes", None
    cat = TYPE_MAP.get((fields.get("issuetype") or {}).get("name"))
    if cat is None:
        return None, f"issue type {(fields.get('issuetype') or {}).get('name')} is not customer-facing"
    return cat, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("export")
    ap.add_argument("-o", "--output", required=True)
    a = ap.parse_args()

    data = json.load(open(a.export, encoding="utf-8"))
    out = {"product": "Spare Parts Inventory Manager", "project": data["project"],
           "version": data["version"], "release_date": data["releaseDate"],
           "included": [], "excluded": [], "flags": []}

    for it in data["issues"]:
        f = it["fields"]
        cat, reason = classify(f)
        if reason:
            out["excluded"].append({"key": it["key"], "summary": f["summary"], "reason": reason})
            continue
        desc = (f.get("description") or "").strip()
        rn = (f.get("customfield_10100") or "").strip()
        out["included"].append({
            "key": it["key"], "category": cat, "type": f["issuetype"]["name"],
            "priority": f["priority"]["name"], "components": [c["name"] for c in f["components"]],
            "summary": f["summary"], "description": desc, "release_note_field": rn or None})
        if not rn and len(desc.split()) < MIN_WORDS:
            out["flags"].append({"key": it["key"],
                                 "issue": "Description too thin to write a reliable note. Ask the owner for details."})

    json.dump(out, open(a.output, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print(f"{data['version']}: {len(out['included'])} included, "
          f"{len(out['excluded'])} excluded, {len(out['flags'])} flagged -> {a.output}")


if __name__ == "__main__":
    sys.exit(main())
