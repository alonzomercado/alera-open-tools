import unittest
from catalog_tools import clean, duplicates, shopify_row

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
