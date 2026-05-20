#!/usr/bin/env python3
"""Build a concise Viral Engine brief from a JSONL session log."""

from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path


def load_rows(path: Path) -> list[dict]:
    rows: list[dict] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{path}:{line_number}: invalid JSON: {exc}") from exc
    return rows


def top_counts(rows: list[dict], field: str, limit: int = 5) -> list[tuple[str, int]]:
    counter: collections.Counter[str] = collections.Counter()
    for row in rows:
        value = row.get(field)
        if isinstance(value, str) and value.strip():
            counter[value.strip()] += 1
    return counter.most_common(limit)


def bullet_lines(items: list[str], fallback: str) -> str:
    if not items:
        return f"- {fallback}"
    return "\n".join(f"- {item}" for item in items)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a Viral Engine daily brief from JSONL.")
    parser.add_argument("log", type=Path, help="Path to session JSONL log.")
    parser.add_argument("--niche", default="", help="Optional niche name for the title.")
    parser.add_argument("--limit", type=int, default=10, help="Maximum examples per section.")
    args = parser.parse_args()

    rows = load_rows(args.log)
    strong = [row for row in rows if row.get("classification") == "strong_match"]
    useful = strong or [row for row in rows if row.get("classification") == "weak_match"]

    hooks = [row.get("hook", "").strip() for row in useful if row.get("hook")]
    notes = [row.get("notes", "").strip() for row in useful if row.get("notes")]
    creators = top_counts(useful, "creator", args.limit)
    formats = top_counts(useful, "format", args.limit)

    title_niche = f" - {args.niche}" if args.niche else ""
    print(f"# Viral Engine Brief{title_niche}\n")
    print(f"Items reviewed: {len(rows)}")
    print(f"Strong matches: {len(strong)}")
    print(f"Useful items: {len(useful)}\n")

    print("## Winning Hooks")
    print(bullet_lines(hooks[: args.limit], "No hooks logged yet."))
    print()

    print("## Creators To Watch")
    creator_lines = [f"{creator} ({count})" for creator, count in creators]
    print(bullet_lines(creator_lines, "No creators logged yet."))
    print()

    print("## Formats")
    format_lines = [f"{fmt} ({count})" for fmt, count in formats]
    print(bullet_lines(format_lines, "No formats logged yet."))
    print()

    print("## Content Angles")
    print(bullet_lines(notes[: args.limit], "No notes logged yet."))
    print()

    print("## Next Actions")
    print("- Turn the top 3 hooks into post drafts.")
    print("- Re-run the strongest search seed in the next session.")
    print("- Add 3 adjacent keywords from the best-performing posts.")


if __name__ == "__main__":
    main()

