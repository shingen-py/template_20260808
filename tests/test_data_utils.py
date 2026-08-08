import tempfile
import unittest
from pathlib import Path

from data_utils import available_categories, filter_records, load_records


ROOT = Path(__file__).resolve().parent.parent


class DataUtilsTest(unittest.TestCase):
    def test_sample_csv_can_be_loaded(self):
        records = load_records(ROOT / "data" / "sample.csv")

        self.assertEqual(6, len(records))
        self.assertEqual("S001", records[0]["id"])

    def test_categories_are_unique_and_sorted(self):
        records = load_records(ROOT / "data" / "sample.csv")

        self.assertEqual(["カフェ", "公園", "文化"], available_categories(records))

    def test_filter_uses_category_and_keyword(self):
        records = load_records(ROOT / "data" / "sample.csv")

        results = filter_records(records, category="文化", keyword="中心街")

        self.assertEqual(["S004"], [record["id"] for record in results])

    def test_filter_returns_empty_list_when_nothing_matches(self):
        records = load_records(ROOT / "data" / "sample.csv")

        self.assertEqual([], filter_records(records, keyword="存在しない語"))

    def test_missing_required_column_is_reported(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "broken.csv"
            csv_path.write_text("id,name\nS001,名前\n", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "必須列"):
                load_records(csv_path)


if __name__ == "__main__":
    unittest.main()
