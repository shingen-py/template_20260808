"""CSVデータの読み込みと絞り込み。

画面から独立させ、初心者でも処理を読みやすく、テストしやすい形にしている。
"""

from __future__ import annotations

import csv
from pathlib import Path


REQUIRED_FIELDS = {
    "id",
    "name",
    "category",
    "area",
    "description",
    "source_name",
    "source_url",
}


def load_records(csv_path: str | Path) -> list[dict[str, str]]:
    """UTF-8のCSVを読み、必須列とID重複を確認する。"""

    path = Path(csv_path)
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        fields = set(reader.fieldnames or [])
        missing = REQUIRED_FIELDS - fields
        if missing:
            names = ", ".join(sorted(missing))
            raise ValueError(f"CSVに必須列がありません: {names}")

        records = []
        seen_ids = set()
        for line_number, row in enumerate(reader, start=2):
            record = {key: (value or "").strip() for key, value in row.items()}
            if not record["id"]:
                raise ValueError(f"{line_number}行目のidが空です")
            if record["id"] in seen_ids:
                raise ValueError(f"idが重複しています: {record['id']}")
            seen_ids.add(record["id"])
            records.append(record)

    return records


def available_categories(records: list[dict[str, str]]) -> list[str]:
    """空でないカテゴリを重複なし・五十音順で返す。"""

    return sorted({record["category"] for record in records if record["category"]})


def filter_records(
    records: list[dict[str, str]],
    category: str = "すべて",
    keyword: str = "",
) -> list[dict[str, str]]:
    """カテゴリとキーワードで候補を絞り込む。"""

    normalized_keyword = keyword.strip().casefold()
    results = []

    for record in records:
        if category != "すべて" and record["category"] != category:
            continue

        searchable_text = " ".join(
            [record["name"], record["area"], record["description"]]
        ).casefold()
        if normalized_keyword and normalized_keyword not in searchable_text:
            continue

        results.append(record)

    return results
