#!/usr/bin/env python3
"""Copy the latest weekly summary into a standalone Jekyll archive."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.services.pages import _pages_post_body  # noqa: E402


SUMMARY_NAME = re.compile(
    r"^horizon-(\d{4}-\d{2}-\d{2})-(?P<lang>[A-Za-z]{2,3}(?:-[A-Za-z0-9]+)?)\.md$"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default="data-entertainment")
    parser.add_argument("--output-dir", default="docs/weekly")
    parser.add_argument("--lang", default="zh")
    parser.add_argument("--title", default="Netflix 全球与香港、韩国周榜")
    return parser.parse_args()


def latest_summary(data_dir: Path, lang: str) -> tuple[str, Path]:
    candidates = []
    for path in (data_dir / "summaries").glob(f"horizon-*-{lang}.md"):
        match = SUMMARY_NAME.fullmatch(path.name)
        if not match or match.group("lang") != lang:
            continue
        try:
            summary_date = date.fromisoformat(match.group(1))
        except ValueError:
            continue
        candidates.append((summary_date.isoformat(), path))

    if not candidates:
        raise SystemExit(f"No {lang} weekly summary found in {data_dir / 'summaries'}")
    return max(candidates, key=lambda candidate: candidate[0])


def publish(data_dir: Path, output_dir: Path, lang: str, title: str) -> Path:
    summary_date, source = latest_summary(data_dir, lang)
    summary = source.read_text(encoding="utf-8")

    # Jekyll already displays the title from the front matter.
    heading, newline, body = summary.partition("\n")
    if newline and heading.startswith("# "):
        summary = body.strip()

    front_matter = (
        "---\n"
        "layout: default\n"
        f"title: {json.dumps(f'{title}: {summary_date}', ensure_ascii=False)}\n"
        f"date: {summary_date}\n"
        f"lang: {lang}\n"
        "weekly: true\n"
        "---\n\n"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / f"{summary_date}.md"
    destination.write_text(
        front_matter + _pages_post_body(summary, lang), encoding="utf-8"
    )
    return destination


def main() -> None:
    args = parse_args()
    destination = publish(
        Path(args.data_dir), Path(args.output_dir), args.lang, args.title
    )
    print(f"Published weekly Pages source: {destination}")


if __name__ == "__main__":
    main()
