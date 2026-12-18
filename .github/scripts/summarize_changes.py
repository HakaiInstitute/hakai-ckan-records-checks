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


def read_rows(path: Path):
    if not path.exists():
        return None
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def category(message: str) -> str:
    """Issue type, same grouping the dashboard chart uses (text before the first ':')."""
    return message.split(":")[0]


def cell(text: str) -> str:
    """Make text safe for a table cell; a zero-width space stops '@names' from notifying anyone."""
    return text.replace("|", "/").replace("\n", " ").replace("@", "@​")


def delta(old: int, new: int) -> str:
    return f"{new - old:+d}" if new != old else "0"


def type_change(old: int, new: int) -> str:
    """How one issue type changed since the last run."""
    if old == 0:
        return f"new (+{new})"
    return delta(old, new) if new != old else "unchanged"


def build_summary(previous_dir: Path, current_dir: Path, dashboard_url: str, run_url: str, mentions: str) -> str:
    old_issues = read_rows(previous_dir / "issues_list.csv")
    old_catalog = read_rows(previous_dir / "catalog_summary.csv")
    new_issues = read_rows(current_dir / "issues_list.csv") or []
    new_catalog = read_rows(current_dir / "catalog_summary.csv") or []
    has_previous = old_issues is not None and old_catalog is not None

    # An issue is a (record, message) pair; the same pair repeated in the CSV counts once.
    new_pairs = {(r["record_id"], r["message"]) for r in new_issues}
    new_with_issues = {rid for rid, _ in new_pairs}
    new_counts = Counter(category(m) for _, m in new_pairs)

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

    # High-level statement, always included so the issue is never empty even when nothing changed.
    total = len(new_catalog)
    pct = f" ({len(new_with_issues) / total:.0%})" if total else ""
    out += [
        f"**This run checked {total} records. {len(new_with_issues)}{pct} have at least one issue, "
        f"{len(new_pairs)} issues in total.**",
        "",
    ]

    if not has_previous:
        out += ["No previous results were found to compare against, so this is a snapshot of the current state.", ""]
        if new_counts:
            out += ["### Issues by type", "", "| Issue type | Issues |", "|:--|--:|"]
            out += [f"| {cell(c)} | {n} |" for c, n in sorted(new_counts.items(), key=lambda kv: (-kv[1], kv[0]))]
        else:
            out.append("No issues found.")
        return "\n".join(out).rstrip() + "\n"

    old_pairs = {(r["record_id"], r["message"]) for r in old_issues}
    old_with_issues = {rid for rid, _ in old_pairs}
    old_counts = Counter(category(m) for _, m in old_pairs)
    old_total = len(old_catalog)

    out += [
        "### Totals compared with the last run",
        "",
        "| | Previous | Now | Change |",
        "|:--|--:|--:|--:|",
        f"| Records in the catalogue | {old_total} | {total} | {delta(old_total, total)} |",
        f"| Records with issues | {len(old_with_issues)} | {len(new_with_issues)} "
        f"| {delta(len(old_with_issues), len(new_with_issues))} |",
        f"| Total issues | {len(old_pairs)} | {len(new_pairs)} | {delta(len(old_pairs), len(new_pairs))} |",
        "",
    ]

    if new_counts:
        # Only issue types that are still reported; each one shows how it changed since the last run.
        out += [
            "### Issues by type",
            "",
            "| Issue type | Previous | Now | Change |",
            "|:--|--:|--:|:--|",
        ]
        out += [
            f"| {cell(c)} | {old_counts[c]} | {n} | {type_change(old_counts[c], n)} |"
            for c, n in sorted(new_counts.items(), key=lambda kv: (-kv[1], kv[0]))
        ]
        out.append("")
    else:
        out += ["No issues found.", ""]

    if (total, new_pairs) == (old_total, old_pairs):
        out.append("No changes since the last run.")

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
