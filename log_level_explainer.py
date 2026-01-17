"""
Log Level Explainer - Quick reference for common logging levels.
"""

import argparse
import json
import sys
from typing import Dict, List


LOG_LEVELS: List[Dict[str, object]] = [
    {
        "level": "TRACE",
        "severity": 0,
        "aliases": [],
        "description": "Most detailed logs; step-by-step execution for deep debugging.",
    },
    {
        "level": "DEBUG",
        "severity": 1,
        "aliases": [],
        "description": "Diagnostic details for troubleshooting and developer insight.",
    },
    {
        "level": "INFO",
        "severity": 2,
        "aliases": [],
        "description": "Normal runtime events like startup, shutdown, and milestones.",
    },
    {
        "level": "NOTICE",
        "severity": 3,
        "aliases": [],
        "description": "Significant but expected events that may need attention.",
    },
    {
        "level": "WARN",
        "severity": 4,
        "aliases": ["WARNING"],
        "description": "Unexpected situations that are recoverable but worth review.",
    },
    {
        "level": "ERROR",
        "severity": 5,
        "aliases": [],
        "description": "Failures that prevent part of an operation from completing.",
    },
    {
        "level": "CRITICAL",
        "severity": 6,
        "aliases": ["FATAL"],
        "description": "Severe failures that may stop the system or require immediate action.",
    },
]


def lookup_by_level(level: str) -> List[Dict[str, object]]:
    needle = level.lower()
    return [
        row
        for row in LOG_LEVELS
        if row["level"].lower() == needle
        or needle in [alias.lower() for alias in row["aliases"]]
    ]


def lookup_by_text(query: str) -> List[Dict[str, object]]:
    needle = query.lower()
    results = []
    for row in LOG_LEVELS:
        aliases = ", ".join(row["aliases"]) if row["aliases"] else ""
        haystack = f"{row['level']} {aliases} {row['description']}".lower()
        if needle in haystack:
            results.append(row)
    return results


def print_table(rows: List[Dict[str, object]], quiet: bool = False) -> None:
    if not quiet:
        print("=" * 66)
        print("         LOG LEVEL EXPLAINER")
        print("=" * 66)

    if not rows:
        print("No matches found.")
        if not quiet:
            print("\nMore tools: https://entrytocyber.com")
            print("=" * 66)
        return

    header = f"{'Level':<10} {'Severity':<8} {'Aliases':<16} Description"
    print(header)
    print("-" * len(header))
    for row in rows:
        aliases = ", ".join(row["aliases"]) if row["aliases"] else "-"
        line = f"{row['level']:<10} {row['severity']:<8} {aliases:<16} {row['description']}"
        print(line)

    if not quiet:
        print("\nMore tools: https://entrytocyber.com")
        print("=" * 66)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Log Level Explainer - Understand common logging levels and severity."
    )
    parser.add_argument("query", nargs="?", help="Level name or search text")
    parser.add_argument("-l", "--level", help="Exact log level (e.g., INFO, WARN)")
    parser.add_argument("-s", "--search", help="Search by text")
    parser.add_argument("--list", action="store_true", help="List all log levels")
    parser.add_argument("-j", "--json", action="store_true", help="Output JSON")
    parser.add_argument("-q", "--quiet", action="store_true", help="Output rows only")

    args = parser.parse_args()

    if args.list:
        rows = LOG_LEVELS
    else:
        level = args.level
        search = args.search

        if args.query and not level and not search:
            query_upper = args.query.upper()
            level_names = {row["level"] for row in LOG_LEVELS}
            alias_names = {alias for row in LOG_LEVELS for alias in row["aliases"]}
            if query_upper in level_names or query_upper in alias_names:
                level = query_upper
            else:
                search = args.query

        if level:
            rows = lookup_by_level(level)
        elif search:
            rows = lookup_by_text(search)
        else:
            parser.print_help()
            return 1

    if args.json:
        print(json.dumps(rows, indent=2))
    else:
        print_table(rows, quiet=args.quiet)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
