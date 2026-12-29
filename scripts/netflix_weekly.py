#!/usr/bin/env python3
"""Build and send weekly Netflix global and regional Top 10 reports."""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import sys
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from io import TextIOWrapper
from pathlib import Path
from typing import Callable, Iterable, TextIO, TypeVar
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

COUNTRY_TSV_URL = "https://www.netflix.com/tudum/top10/data/all-weeks-countries.tsv"
GLOBAL_TSV_URL = "https://www.netflix.com/tudum/top10/data/all-weeks-global.tsv"
GLOBAL_KEY = "GLOBAL"
REGIONS = (("HK", "香港"), ("KR", "韩国"))
COUNTRY_CATEGORIES = {"Films": "电影", "TV": "电视剧"}
GLOBAL_CATEGORIES = {
    "Films (English)": "英语电影",
    "Films (Non-English)": "非英语电影",
    "TV (English)": "英语电视剧",
    "TV (Non-English)": "非英语电视剧",
}
COMMON_COLUMNS = {
    "week",
    "category",
    "weekly_rank",
    "show_title",
    "cumulative_weeks_in_top_10",
}
BEIJING_TZ = timezone(timedelta(hours=8))
T = TypeVar("T")


class ChartDataError(ValueError):
    """Raised when the official chart is incomplete or malformed."""


@dataclass(frozen=True)
class ChartEntry:
    rank: int
    title: str
    weeks: int


@dataclass(frozen=True)
class ChartCategory:
    key: str
    label: str
    entries: tuple[ChartEntry, ...]


@dataclass(frozen=True)
class ChartGroup:
    key: str
    name: str
    week_end: date
    categories: tuple[ChartCategory, ...]

    def entries(self) -> Iterable[ChartEntry]:
        for category in self.categories:
            yield from category.entries


def _parse_chart(
    stream: TextIO | Iterable[str],
    *,
    group_names: dict[str, str],
    category_names: dict[str, str],
    country_rows: bool,
) -> list[ChartGroup]:
    """Select the latest complete top 10 for every requested chart category."""
    reader = csv.DictReader(stream, delimiter="\t")
    if reader.fieldnames is None:
        raise ChartDataError("Netflix chart TSV is empty")

    required = set(COMMON_COLUMNS)
    if country_rows:
        required.add("country_iso2")
    missing = required.difference(reader.fieldnames)
    if missing:
        raise ChartDataError(f"Netflix chart TSV is missing columns: {sorted(missing)}")

    latest: dict[str, date] = {}
    selected: dict[str, dict[tuple[str, int], ChartEntry]] = {}

    for line_number, row in enumerate(reader, start=2):
        group_key = (
            (row.get("country_iso2") or "").strip()
            if country_rows
            else GLOBAL_KEY
        )
        category = (row.get("category") or "").strip()
        if group_key not in group_names or category not in category_names:
            continue

        try:
            week_end = date.fromisoformat((row.get("week") or "").strip())
        except ValueError as exc:
            raise ChartDataError(f"Invalid week on TSV line {line_number}") from exc

        if group_key in latest:
            if week_end < latest[group_key]:
                continue
            if week_end > latest[group_key]:
                latest[group_key] = week_end
                selected[group_key] = {}
        else:
            latest[group_key] = week_end
            selected[group_key] = {}

        try:
            rank = int((row.get("weekly_rank") or "").strip())
        except ValueError as exc:
            raise ChartDataError(f"Invalid rank on TSV line {line_number}") from exc
        if not 1 <= rank <= 10:
            continue

        show_title = (row.get("show_title") or "").strip()
        if not show_title:
            raise ChartDataError(f"Missing title on TSV line {line_number}")
        # A show can occupy multiple ranks in the same week for different
        # seasons. The season title distinguishes those entries.
        season_title = (row.get("season_title") or "").strip()
        title = show_title if season_title in {"", "N/A"} else season_title

        weeks_text = (row.get("cumulative_weeks_in_top_10") or "").strip()
        try:
            weeks = int(weeks_text)
        except ValueError:
            weeks = 0

        key = (category, rank)
        existing = selected[group_key].get(key)
        if existing is not None and existing.title != title:
            raise ChartDataError(
                f"Duplicate {group_key} {category} rank {rank} for {week_end}"
            )
        selected[group_key][key] = ChartEntry(rank=rank, title=title, weeks=weeks)

    groups = []
    for group_key, group_name in group_names.items():
        if group_key not in latest:
            raise ChartDataError(f"No Netflix chart found for {group_key}")

        categories = []
        for category, label in category_names.items():
            entries = []
            for rank in range(1, 11):
                entry = selected[group_key].get((category, rank))
                if entry is None:
                    raise ChartDataError(
                        f"Incomplete {group_key} {category} chart for "
                        f"{latest[group_key]}: missing rank {rank}"
                    )
                entries.append(entry)
            categories.append(
                ChartCategory(key=category, label=label, entries=tuple(entries))
            )

        groups.append(
            ChartGroup(
                key=group_key,
                name=group_name,
                week_end=latest[group_key],
                categories=tuple(categories),
            )
        )
    return groups


def parse_country_chart(stream: TextIO | Iterable[str]) -> list[ChartGroup]:
    return _parse_chart(
        stream,
        group_names=dict(REGIONS),
        category_names=COUNTRY_CATEGORIES,
        country_rows=True,
    )


def parse_global_chart(stream: TextIO | Iterable[str]) -> ChartGroup:
    return _parse_chart(
        stream,
        group_names={GLOBAL_KEY: "全球"},
        category_names=GLOBAL_CATEGORIES,
        country_rows=False,
    )[0]


def fetch_tsv(url: str, parser: Callable[[TextIO], T]) -> T:
    request = Request(
        url,
        headers={
            "User-Agent": "Horizon-Weekly/1.0",
            "Accept-Encoding": "gzip",
        },
    )
    with urlopen(request, timeout=120) as response:
        compressed = (response.headers.get("Content-Encoding") or "").lower() == "gzip"
        stream = gzip.GzipFile(fileobj=response) if compressed else response
        with TextIOWrapper(stream, encoding="utf-8-sig", newline="") as text:
            return parser(text)


def read_tsv(path: Path, parser: Callable[[TextIO], T]) -> T:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return parser(handle)


def unique_titles(charts: list[ChartGroup]) -> list[str]:
    return list(
        dict.fromkeys(
            entry.title for chart in charts for entry in chart.entries()
        )
    )


def normalize_translations(
    payload: dict | None, expected_titles: Iterable[str]
) -> dict[str, str]:
    if not isinstance(payload, dict):
        return {}
    raw = payload.get("translations", payload)
    if not isinstance(raw, dict):
        return {}

    translations = {}
    for title in expected_titles:
        value = raw.get(title)
        if not isinstance(value, str):
            continue
        translated = " ".join(value.split())
        if translated and len(translated) <= 200:
            translations[title] = translated
    return translations


async def translate_titles(titles: list[str], ai_config) -> dict[str, str]:
    """Translate titles in one batch; callers can fall back to the originals."""
    from src.ai.client import create_ai_client
    from src.ai.utils import parse_json_response

    client = create_ai_client(ai_config)
    response = await client.complete(
        system=(
            "你是影视标题翻译助手。请把给定的 Netflix 剧名和电影名翻译成简体中文；"
            "有通用官方中文译名时使用官方译名，否则给出自然的直译，不要补充剧情。"
            "只输出 JSON 对象，键必须与输入的原标题逐字一致，值为中文译名，不要输出解释。"
        ),
        user=json.dumps(titles, ensure_ascii=False),
        temperature=0.1,
        max_tokens=8192,
    )
    return normalize_translations(parse_json_response(response), titles)


def markdown_escape(value: str) -> str:
    for character in ("\\", "`", "*", "_", "[", "]"):
        value = value.replace(character, f"\\{character}")
    return value.replace("<", "&lt;").replace(">", "&gt;")


def format_title(entry: ChartEntry, translations: dict[str, str]) -> str:
    original = entry.title
    translated = translations.get(original, "")
    if translated and translated != original:
        return (
            f"**{markdown_escape(translated)}**"
            f"（{markdown_escape(original)}）"
        )
    return f"**{markdown_escape(original)}**"


def render_report(
    charts: list[ChartGroup], translations: dict[str, str] | None = None
) -> str:
    translations = translations or {}
    week_ends = {chart.week_end for chart in charts}
    same_week = len(week_ends) == 1
    chart_count = sum(len(chart.categories) for chart in charts)
    lines = [
        "# Netflix 全球与香港、韩国电影及电视剧周榜",
        "",
    ]

    if same_week:
        week_end = next(iter(week_ends))
        week_start = week_end - timedelta(days=6)
        lines.append(
            f"> 统计周期：{week_start.isoformat()} 至 {week_end.isoformat()}。"
            f"共 {chart_count} 个榜单，每榜前 10 名。"
        )
    else:
        lines.append("> 以下为各榜单最新一期官方周榜，统计周期分别标注。")
    lines.append("")

    for chart in charts:
        period = f"{chart.week_end - timedelta(days=6)} 至 {chart.week_end}"
        if not same_week:
            lines.append(f"## {chart.name}（{period}）")
        else:
            lines.append(f"## {chart.name}")
        lines.append("")

        for category in chart.categories:
            lines.extend((f"### {category.label} Top 10", ""))
            for entry in category.entries:
                weeks = (
                    f"；累计在榜 {entry.weeks} 周" if entry.weeks > 0 else ""
                )
                lines.append(
                    f"{entry.rank}. {format_title(entry, translations)}{weeks}"
                )
            lines.append("")

    source_note = (
        "数据来源：[Netflix Tudum Top 10](https://www.netflix.com/tudum/top10/) "
        "官方全球及地区周榜；“累计在榜周数”为该条目进入对应榜单前 10 的累计周数。"
    )
    if translations:
        source_note += "中文标题为 AI 辅助翻译，请以括号内的原始标题为准。"

    lines.extend(["---", source_note, ""])
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="data/config.entertainment.json")
    parser.add_argument("--data-dir", default="data-entertainment")
    parser.add_argument(
        "--country-input",
        "--input",
        dest="country_input",
        type=Path,
        help="Read a downloaded country TSV instead of fetching Netflix.",
    )
    parser.add_argument(
        "--global-input",
        type=Path,
        help="Read a downloaded global TSV instead of fetching Netflix.",
    )
    parser.add_argument(
        "--date",
        help="Summary filename date in YYYY-MM-DD; defaults to today in Beijing.",
    )
    parser.add_argument("--skip-translation", action="store_true")
    parser.add_argument("--skip-email", action="store_true")
    return parser.parse_args()


def main() -> None:
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")
    args = parse_args()
    if args.date:
        report_date = date.fromisoformat(args.date).isoformat()
    else:
        report_date = datetime.now(BEIJING_TZ).date().isoformat()

    country_charts = (
        read_tsv(args.country_input, parse_country_chart)
        if args.country_input
        else fetch_tsv(COUNTRY_TSV_URL, parse_country_chart)
    )
    global_chart = (
        read_tsv(args.global_input, parse_global_chart)
        if args.global_input
        else fetch_tsv(GLOBAL_TSV_URL, parse_global_chart)
    )
    charts = [global_chart, *country_charts]
    titles = unique_titles(charts)

    from src.storage.manager import StorageManager

    storage = StorageManager(data_dir=args.data_dir, config_path=args.config)
    config = storage.load_config()

    translations = {}
    if not args.skip_translation:
        try:
            import asyncio

            translations = asyncio.run(translate_titles(titles, config.ai))
            print(f"Translated {len(translations)}/{len(titles)} unique titles")
        except Exception as exc:
            print(
                f"Warning: title translation failed; keeping original titles: {exc}",
                file=sys.stderr,
            )

    report = render_report(charts, translations)
    path = storage.save_daily_summary(report_date, report, language="zh")
    print(f"Saved Netflix weekly report: {path}")

    if args.skip_email or config.email is None or not config.email.enabled:
        print("Email delivery skipped")
        return

    subscribers = storage.load_subscribers()
    if not subscribers:
        print("No email subscribers configured")
        return

    from src.services.email import EmailManager

    latest_week = max(chart.week_end for chart in charts)
    subject = f"Netflix 全球及香港、韩国周榜（截至 {latest_week.isoformat()}）"
    email = EmailManager(config.email)
    sent = email.send_daily_summary(report, subject, subscribers, language="zh")
    print(f"Sent weekly Netflix report to {sent}/{len(subscribers)} subscribers")


if __name__ == "__main__":
    main()
