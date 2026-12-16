import json
import tempfile
import unittest
from pathlib import Path
from catalog_tools import clean, csv_to_json, duplicates, shopify_row

class CatalogTests(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(clean({"title":"  A   book "}),{"title":"A book"})
    def test_duplicates(self):
        self.assertEqual(duplicates([{"isbn":"0306406152"},{"isbn":"9780306406157"}]),{"9780306406157":[0,1]})
    def test_shopify(self):
        self.assertEqual(shopify_row({"title":"Example","isbn":"9780306406157"})["Status"],"draft")
    def test_invalid(self):
        with self.assertRaises(ValueError):
            shopify_row({"title":"Example","isbn":"bad"})

    def test_csv_to_json_utf8_bom_and_unicode(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "input.csv"
            target = Path(folder) / "output.json"
            source.write_text(
                "title,isbn,publisher\n  Cafe\u0301  ,0306406152,Example Press\n",
                encoding="utf-8-sig",
            )
            csv_to_json(source, target)
            self.assertEqual(
                json.loads(target.read_text(encoding="utf-8")),
                [{"title": "Café", "isbn": "0306406152", "publisher": "Example Press"}],
            )
