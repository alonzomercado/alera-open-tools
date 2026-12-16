import subprocess
import sys
import unittest
from pathlib import Path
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

    def test_cli_exit_status(self):
        script = Path(__file__).with_name("isbn_validator.py")
        for values, expected in ((["9780306406157"], 0),
                                 (["9780306406157", "invalid"], 1)):
            with self.subTest(values=values):
                result = subprocess.run(
                    [sys.executable, str(script), *values],
                    capture_output=True, text=True, check=False,
                )
                self.assertEqual(result.returncode, expected)


if __name__ == "__main__":
    unittest.main()
