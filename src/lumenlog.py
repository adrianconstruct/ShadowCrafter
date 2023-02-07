"""Entry point and CLI glue for LumenLog."""
from __future__ import annotations

import argparse
from datetime import datetime
from typing import List

from .prompts import pick_prompts
from .storage import append_entry, list_entries

DEFAULT_PROMPT_COUNT = 2


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Lightweight command-line journaling with guided prompts."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    new_parser = subparsers.add_parser("new", help="Add a new log entry.")
    new_parser.add_argument("--entry", help="Inline entry text.")
    new_parser.add_argument(
        "--prompt-count", type=int, default=DEFAULT_PROMPT_COUNT, help="How many prompts to rotate through."
    )
    new_parser.add_argument(
        "--tag", action="append", default=[], help="Tag applied to the entry."
    )

    review_parser = subparsers.add_parser("review", help="List entries for a date.")
    review_parser.add_argument(
        "--date", help="ISO date to review (defaults to today)."
    )

    return parser


def _render_review(entries: List[dict]) -> None:
    if not entries:
        print("No entries found for that day yet.")
        return

    for idx, entry in enumerate(entries, start=1):
        print(f"Entry {idx}: {entry['timestamp']} ({', '.join(entry['tags'] or ['untagged'])})")
        print(entry["message"])
        print("-" * 40)


def _parse_date(value: str | None) -> datetime:
    if value:
        return datetime.fromisoformat(value)
    return datetime.utcnow()


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()

    if args.command == "new":
        prompts = pick_prompts(args.prompt_count)
        message = args.entry or "\n".join(["Prompt: " + prompt for prompt in prompts])
        path = append_entry(message, prompts, args.tag)
        print(f"Saved entry to {path.as_posix()}")
    elif args.command == "review":
        target_date = _parse_date(args.date)
        entries = list_entries(target_date)
        _render_review(entries)


if __name__ == "__main__":
    main()
