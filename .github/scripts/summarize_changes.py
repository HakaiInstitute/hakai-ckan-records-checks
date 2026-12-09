#!/usr/bin/env python3
"""Build a Markdown summary of what changed between two runs of the CKAN checker.

Compares the previous run's `issues_list.csv` / `catalog_summary.csv` against the
current run's and writes a GitHub issue body. Standard library only, so it can run
before/without installing the project.

Usage:
    summarize_changes.py --previous DIR --current DIR --dashboard-url URL \
        [--run-url URL] [--mentions "@a @b"] --output FILE
"""

import argparse
import csv
from collections import Counter
from pathlib import Path

CATALOGUE_URL = "https://catalogue.hakai.org/dataset/"
# GitHub issue bodies are capped at 65,536 characters; keep long lists short.
MAX_LISTED = 40


def read_rows(path: Path):
    if not path.exists():
        return None
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def category(message: str) -> str:
    """Issue category, same grouping the dashboard chart uses (text before the first ':')."""
    return message.split(":")[0]


def code(text: str) -> str:
    """Inline code span. Also stops '@names' inside issue messages from notifying anyone."""
    return "`" + text.replace("`", "'").replace("\n", " ") + "`"


def delta(old: int, new: int) -> str:
    return f"{new - old:+d}" if new != old else "0"


def record_link(record_id: str, titles: dict, names: dict) -> str:
    title = titles.get(record_id) or record_id
    name = names.get(record_id)
    title = title.replace("[", "(").replace("]", ")")
    return f"[{title}]({CATALOGUE_URL}{name})" if name else title


def issue_lines(pairs, titles, names):
    lines = [
        f"- {record_link(record_id, titles, names)}: {code(message)}"
        for record_id, message in sorted(pairs, key=lambda p: (titles.get(p[0], p[0]), p[1]))
    ]
    if len(lines) > MAX_LISTED:
        extra = len(lines) - MAX_LISTED
        lines = lines[:MAX_LISTED] + [f"- … and {extra} more (see the dashboard for the full list)"]
    return lines


def outstanding_table(counts: Counter) -> list:
    """Table of current issue counts by type (empty list if there are no issues)."""
    if not counts:
        return ["No issues found."]
    rows = ["### Outstanding issues by type", "", "| Issue type | Issues |", "|:--|--:|"]
    rows += [f"| {c.replace('|', '/')} | {n} |" for c, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))]
    return rows + [""]


def build_summary(previous_dir: Path, current_dir: Path, dashboard_url: str, run_url: str, mentions: str) -> str:
    old_issues = read_rows(previous_dir / "issues_list.csv")
    new_issues = read_rows(current_dir / "issues_list.csv") or []
    old_catalog = read_rows(previous_dir / "catalog_summary.csv")
    new_catalog = read_rows(current_dir / "catalog_summary.csv") or []

    titles, names = {}, {}
    for row in (old_catalog or []) + new_catalog:  # new rows win, so current titles are used
        titles[row["id"]] = row.get("title", "")
        names[row["id"]] = row.get("name", "")

    new_pairs = {(r["record_id"], r["message"]) for r in new_issues}
    out = []
    if mentions:
        out += [mentions, ""]
    out += [
        "## CKAN Checker results",
        "",
        f"**Dashboard:** {dashboard_url}  ",
        f"**Issues overview:** {dashboard_url.rstrip('/')}/issues/  ",
    ]
    if run_url:
        out.append(f"**Workflow run:** {run_url}")
    out.append("")

    new_with_issues = {rid for rid, _ in new_pairs}
    # High-level statement, always included so the issue is never empty even when nothing changed.
    total = len(new_catalog)
    pct = f" ({len(new_with_issues) / total:.0%})" if total else ""
    out += [
        f"**This run checked {total} records. {len(new_with_issues)}{pct} have at least one issue, "
        f"{len(new_pairs)} issues in total.**",
        "",
    ]

    new_counts = Counter(category(m) for _, m in new_pairs)
    if old_issues is None or old_catalog is None:
        out += ["No previous results were found to compare against, so this is a snapshot of the current state.", ""]
        out += outstanding_table(new_counts)
        return "\n".join(out).rstrip() + "\n"

    old_pairs = {(r["record_id"], r["message"]) for r in old_issues}
    old_with_issues = {rid for rid, _ in old_pairs}
    added = new_pairs - old_pairs
    resolved = old_pairs - new_pairs

    old_ids = {r["id"] for r in old_catalog}
    new_ids = {r["id"] for r in new_catalog}
    added_records = new_ids - old_ids
    removed_records = old_ids - new_ids

    out += [
        "### Summary since the last run",
        "",
        "| | Previous | Now | Change |",
        "|:--|--:|--:|--:|",
        f"| Records in the catalogue | {len(old_ids)} | {len(new_ids)} | {delta(len(old_ids), len(new_ids))} |",
        f"| Records with issues | {len(old_with_issues)} | {len(new_with_issues)} "
        f"| {delta(len(old_with_issues), len(new_with_issues))} |",
        f"| Total issues | {len(old_pairs)} | {len(new_pairs)} | {delta(len(old_pairs), len(new_pairs))} |",
        "",
    ]

    if not (added or resolved or added_records or removed_records):
        still = " The issues below are still outstanding." if new_counts else ""
        out += [f"No changes since the last run.{still}", ""]
        out += outstanding_table(new_counts)
        return "\n".join(out).rstrip() + "\n"

    old_counts = Counter(category(m) for _, m in old_pairs)
    changed = sorted(
        (c for c in old_counts.keys() | new_counts.keys() if old_counts[c] != new_counts[c]),
        key=lambda c: (-(abs(new_counts[c] - old_counts[c])), c),
    )
    if changed:
        out += [
            "### Changes by issue type",
            "",
            "| Issue type | Previous | Now | Change |",
            "|:--|--:|--:|--:|",
        ]
        out += [
            f"| {c.replace('|', '/')} | {old_counts[c]} | {new_counts[c]} | {delta(old_counts[c], new_counts[c])} |"
            for c in changed
        ]
        out.append("")

    if added:
        out += [f"### New issues ({len(added)})", ""] + issue_lines(added, titles, names) + [""]
    if resolved:
        out += [f"### Resolved issues ({len(resolved)})", ""] + issue_lines(resolved, titles, names) + [""]
    if added_records:
        out += [f"### Records added to the catalogue ({len(added_records)})", ""]
        out += [f"- {record_link(r, titles, names)}" for r in sorted(added_records, key=lambda r: titles.get(r, r))]
        out.append("")
    if removed_records:
        out += [f"### Records removed from the catalogue ({len(removed_records)})", ""]
        out += [f"- {titles.get(r) or r}" for r in sorted(removed_records, key=lambda r: titles.get(r, r))]
        out.append("")

    return "\n".join(out).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--previous", type=Path, required=True, help="Directory with the previous run's CSVs")
    parser.add_argument("--current", type=Path, required=True, help="Directory with the current run's CSVs")
    parser.add_argument("--dashboard-url", required=True)
    parser.add_argument("--run-url", default="")
    parser.add_argument("--mentions", default="", help="Text placed at the top of the body, e.g. '@a @b'")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    summary = build_summary(args.previous, args.current, args.dashboard_url, args.run_url, args.mentions)
    args.output.write_text(summary, encoding="utf-8")
    print(f"Wrote {args.output} ({len(summary)} characters)")


if __name__ == "__main__":
    main()
