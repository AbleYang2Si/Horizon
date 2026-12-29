import csv
import gzip
import io
from datetime import date

import pytest

from scripts import netflix_weekly


FIELDS = [
    "country_name",
    "country_iso2",
    "week",
    "category",
    "weekly_rank",
    "show_title",
    "season_title",
    "cumulative_weeks_in_top_10",
]


def chart_row(
    category,
    rank,
    title,
    *,
    iso2="HK",
    week="2026-12-20",
    season="N/A",
    weeks=2,
):
    return {
        "country_name": iso2,
        "country_iso2": iso2,
        "week": week,
        "category": category,
        "weekly_rank": rank,
        "show_title": title,
        "season_title": season,
        "cumulative_weeks_in_top_10": weeks,
    }


def tsv_text(rows):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=FIELDS, delimiter="\t")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def country_rows(*, missing_rank=None):
    rows = []
    for iso2, _ in netflix_weekly.REGIONS:
        for category in netflix_weekly.COUNTRY_CATEGORIES:
            for rank in range(1, 12):
                if missing_rank == (iso2, category, rank):
                    continue
                show_title = f"{iso2} {category} Title {rank}"
                season = "N/A"
                if iso2 == "HK" and category == "TV" and rank in {5, 7}:
                    show_title = "Special Ops: Lioness"
                    season = (
                        "Special Ops: Lioness: Season "
                        f"{1 if rank == 5 else 2}"
                    )
                rows.append(
                    chart_row(
                        category,
                        rank,
                        show_title,
                        iso2=iso2,
                        season=season,
                        weeks=rank % 4 + 1,
                    )
                )

    rows.append(
        chart_row(
            "Films",
            1,
            "Old Number One",
            iso2="HK",
            week="2026-12-13",
            weeks=9,
        )
    )
    return rows


def global_rows():
    rows = []
    for category in netflix_weekly.GLOBAL_CATEGORIES:
        for rank in range(1, 12):
            rows.append(
                chart_row(
                    category,
                    rank,
                    f"{category} Title {rank}",
                    iso2="",
                )
            )
    return rows


def entries(group, category):
    return next(item.entries for item in group.categories if item.key == category)


def test_parse_country_chart_selects_latest_top_ten_in_region_order():
    charts = netflix_weekly.parse_country_chart(
        io.StringIO(tsv_text(country_rows()))
    )

    assert [chart.key for chart in charts] == ["HK", "KR"]
    assert all(chart.week_end == date(2026, 12, 20) for chart in charts)
    assert [entry.rank for entry in entries(charts[0], "Films")] == list(range(1, 11))
    assert [entry.rank for entry in entries(charts[0], "TV")] == list(range(1, 11))
    assert entries(charts[0], "Films")[0].title == "HK Films Title 1"
    assert entries(charts[0], "Films")[0].weeks == 2
    assert entries(charts[0], "TV")[4].title == "Special Ops: Lioness: Season 1"
    assert entries(charts[0], "TV")[6].title == "Special Ops: Lioness: Season 2"
    assert all(len(list(chart.entries())) == 20 for chart in charts)


def test_parse_global_chart_selects_four_latest_top_tens():
    chart = netflix_weekly.parse_global_chart(
        io.StringIO(tsv_text(global_rows()))
    )

    assert chart.key == netflix_weekly.GLOBAL_KEY
    assert chart.name == "全球"
    assert [category.key for category in chart.categories] == list(
        netflix_weekly.GLOBAL_CATEGORIES
    )
    assert entries(chart, "Films (English)")[0].title == "Films (English) Title 1"
    assert entries(chart, "TV (Non-English)")[9].rank == 10
    assert len(list(chart.entries())) == 40


def test_fetch_tsv_decodes_gzip_response(monkeypatch):
    payload = gzip.compress(tsv_text(country_rows()).encode("utf-8"))

    class FakeResponse(io.BytesIO):
        headers = {"Content-Encoding": "gzip"}

        def __enter__(self):
            return self

        def __exit__(self, *args):
            self.close()

    monkeypatch.setattr(
        netflix_weekly,
        "urlopen",
        lambda request, timeout: FakeResponse(payload),
    )

    charts = netflix_weekly.fetch_tsv(
        "https://example.com/chart.tsv",
        netflix_weekly.parse_country_chart,
    )
    assert len(charts) == 2
    assert entries(charts[0], "Films")[0].title == "HK Films Title 1"


def test_parse_chart_rejects_an_incomplete_top_ten():
    rows = country_rows(missing_rank=("HK", "TV", 7))

    with pytest.raises(netflix_weekly.ChartDataError, match="missing rank 7"):
        netflix_weekly.parse_country_chart(io.StringIO(tsv_text(rows)))


def test_normalize_translations_accepts_direct_mapping_and_filters_keys():
    titles = ["Original One", "Original Two"]
    payload = {
        "Original One": "  中文译名\n",
        "Original Two": 42,
        "Unexpected": "不应采用",
    }

    assert netflix_weekly.normalize_translations(payload, titles) == {
        "Original One": "中文译名"
    }
    assert netflix_weekly.normalize_translations(
        {"translations": payload}, titles
    )["Original One"] == "中文译名"


def test_render_report_has_eight_charts_and_preserves_original_titles():
    global_chart = netflix_weekly.parse_global_chart(
        io.StringIO(tsv_text(global_rows()))
    )
    country_charts = netflix_weekly.parse_country_chart(
        io.StringIO(tsv_text(country_rows()))
    )
    report = netflix_weekly.render_report(
        [global_chart, *country_charts],
        {"Films (English) Title 1": "英语电影第一名"},
    )

    assert report.startswith("# Netflix 全球与香港、韩国电影及电视剧周榜")
    assert "统计周期：2026-12-14 至 2026-12-20" in report
    assert "共 8 个榜单" in report
    assert report.count("## 全球") == 1
    assert report.count("## 香港") == 1
    assert report.count("## 韩国") == 1
    assert "## 美国" not in report
    assert report.count("### 英语电影 Top 10") == 1
    assert report.count("### 非英语电影 Top 10") == 1
    assert report.count("### 英语电视剧 Top 10") == 1
    assert report.count("### 非英语电视剧 Top 10") == 1
    assert report.count("### 电影 Top 10") == 2
    assert report.count("### 电视剧 Top 10") == 2
    assert sum(line[:1].isdigit() for line in report.splitlines()) == 80
    assert "**英语电影第一名**（Films (English) Title 1）" in report
    assert "**KR TV Title 10**" in report
    assert "Old Number One" not in report
