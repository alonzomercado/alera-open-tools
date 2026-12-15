import unittest
from isbn_validator import is_valid_isbn

class ISBNTests(unittest.TestCase):
    def test_valid(self):
        for value in ("0306406152", "0-8044-2957-X", "9780306406157", "978-0-306-40615-7"):
            with self.subTest(value=value):
                self.assertTrue(is_valid_isbn(value))

    def test_invalid(self):
        for value in ("", "9780306406158", "0306406153", "1234567890128", "978030640615X", "abcdefghij", None):
            with self.subTest(value=value):
                self.assertFalse(is_valid_isbn(value))

if __name__ == "__main__":
    unittest.main()
