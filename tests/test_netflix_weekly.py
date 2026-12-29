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


def chart_tsv(*, missing_rank: tuple[str, str, int] | None = None) -> str:
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=FIELDS, delimiter="\t")
    writer.writeheader()

    for iso2, _ in netflix_weekly.REGIONS:
        for category in netflix_weekly.CATEGORY_NAMES:
            for rank in range(1, 12):
                if missing_rank == (iso2, category, rank):
                    continue
                show_title = f"{iso2} {category} Title {rank}"
                season_title = "N/A"
                if iso2 == "HK" and category == "TV" and rank in {5, 7}:
                    show_title = "Special Ops: Lioness"
                    season_title = (
                        "Special Ops: Lioness: Season "
                        f"{1 if rank == 5 else 2}"
                    )
                writer.writerow(
                    {
                        "country_name": iso2,
                        "country_iso2": iso2,
                        "week": "2026-12-20",
                        "category": category,
                        "weekly_rank": rank,
                        "show_title": show_title,
                        "season_title": season_title,
                        "cumulative_weeks_in_top_10": rank % 4 + 1,
                    }
                )

    # An older week and ranks below the top 10 must not replace the selection.
    writer.writerow(
        {
            "country_name": "US",
            "country_iso2": "US",
            "week": "2026-12-13",
            "category": "Films",
            "weekly_rank": 1,
            "show_title": "Old Number One",
            "season_title": "N/A",
            "cumulative_weeks_in_top_10": 9,
        }
    )
    return output.getvalue()


def test_parse_chart_selects_latest_top_ten_in_region_order():
    charts = netflix_weekly.parse_chart(io.StringIO(chart_tsv()))

    assert [chart.iso2 for chart in charts] == ["US", "HK", "KR"]
    assert all(chart.week_end == date(2026, 12, 20) for chart in charts)
    assert [entry.rank for entry in charts[0].films] == list(range(1, 11))
    assert [entry.rank for entry in charts[0].tv] == list(range(1, 11))
    assert charts[0].films[0].title == "US Films Title 1"
    assert charts[0].films[0].weeks == 2
    assert charts[1].tv[4].title == "Special Ops: Lioness: Season 1"
    assert charts[1].tv[6].title == "Special Ops: Lioness: Season 2"
    assert all(len(chart.entries()) == 20 for chart in charts)


def test_fetch_chart_decodes_gzip_response(monkeypatch):
    payload = gzip.compress(chart_tsv().encode("utf-8"))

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

    charts = netflix_weekly.fetch_chart("https://example.com/chart.tsv")
    assert len(charts) == 3
    assert charts[0].films[0].title == "US Films Title 1"


def test_parse_chart_rejects_an_incomplete_top_ten():
    tsv = chart_tsv(missing_rank=("HK", "TV", 7))

    with pytest.raises(netflix_weekly.ChartDataError, match="missing rank 7"):
        netflix_weekly.parse_chart(io.StringIO(tsv))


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


def test_render_report_has_six_charts_and_preserves_original_titles():
    charts = netflix_weekly.parse_chart(io.StringIO(chart_tsv()))
    report = netflix_weekly.render_report(
        charts, {"US Films Title 1": "美国电影第一名"}
    )

    assert report.startswith("# Netflix 美国、香港、韩国电影与电视剧周榜")
    assert "统计周期：2026-12-14 至 2026-12-20" in report
    assert report.count("## 美国") == 1
    assert report.count("## 香港") == 1
    assert report.count("## 韩国") == 1
    assert report.count("### 电影 Top 10") == 3
    assert report.count("### 电视剧 Top 10") == 3
    assert sum(line[:1].isdigit() for line in report.splitlines()) == 60
    assert "**美国电影第一名**（US Films Title 1）" in report
    assert "**KR TV Title 10**" in report
    assert "Old Number One" not in report
