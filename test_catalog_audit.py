import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from catalog_audit import audit_catalog, canonical_isbn, CatalogFormatError


class CatalogAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "input.csv"
        self.script = Path(__file__).with_name("catalog_audit.py")

    def write(self, content, encoding="utf-8"):
        self.source.write_text(content, encoding=encoding)

    def cli(self, *args):
        return subprocess.run([sys.executable, str(self.script), str(self.source), *args],
                              capture_output=True, text=True, check=False)

    def test_canonical_isbn(self):
        self.assertEqual(canonical_isbn("0-306-40615-2"), "9780306406157")
        self.assertEqual(canonical_isbn("0-8044-2957-X"), "9780804429573")
        self.assertEqual(canonical_isbn("978 0 306 40615 7"), "9780306406157")
        self.assertIsNone(canonical_isbn("9780306406158"))
        self.assertIsNone(canonical_isbn(""))

    def test_audit_reports_issues_and_preserves_rows(self):
        self.write("title,isbn,publisher\nBook A,0306406152,Press\n"
                   "Book A alternate,9780306406157,Press\n"
                   ",9780306406158,\nBook B,,Press\n"
                   "Book C,9780140328721,Press\n")
        report, headers, cleaned = audit_catalog(self.source)
        self.assertEqual(headers, ["title", "isbn", "publisher"])
        self.assertEqual(len(cleaned), 5)
        self.assertEqual(report["duplicate_groups"], [
            {"isbn13": "9780306406157", "records": [1, 2]}])
        self.assertEqual(report["summary"], {
            "records": 5, "records_with_findings": 4, "records_without_findings": 1,
            "errors": 5, "warnings": 1, "duplicate_groups": 1,
            "findings_by_code": {"duplicate_isbn": 2, "invalid_isbn": 1,
                                 "missing_isbn": 1, "missing_publisher": 1,
                                 "missing_title": 1},
        })

    def test_bilingual_headers_bom_and_semicolon(self):
        self.write(" Título ; ISBN ; Editorial ; Notas \n"
                   "  Cafe\u0301   del día ; 978-0-306-40615-7 ;  Una   editorial ;"
                   "\"Descripción\ncon espacios  \"\n", encoding="utf-8-sig")
        report, headers, rows = audit_catalog(self.source, ";")
        self.assertEqual(report["summary"]["records_without_findings"], 1)
        self.assertEqual(headers, ["title", "isbn", "publisher", "Notas"])
        self.assertEqual(rows, [{"title": "Café del día", "isbn": "9780306406157",
                                 "publisher": "Una editorial",
                                 "Notas": "Descripción\ncon espacios  "}])

    def test_publisher_column_is_optional(self):
        self.write("title,isbn\nBook,9780306406157\n")
        report, _, _ = audit_catalog(self.source)
        self.assertFalse(report["findings"])

    def test_invalid_headers_and_records(self):
        for content in ("", "title,publisher\n", "title,título,isbn\n",
                        "title,isbn,\n", "title,isbn\nBook\n",
                        "title,isbn\nBook,9780306406157,Excess\n",
                        'title,isbn\n"Unclosed,9780306406157\n'):
            with self.subTest(content=content):
                self.write(content)
                with self.assertRaises(CatalogFormatError):
                    audit_catalog(self.source)

    def test_header_only_is_empty_valid_catalog(self):
        self.write("title,isbn\n")
        report, _, rows = audit_catalog(self.source)
        self.assertEqual(report["summary"]["records"], 0)
        self.assertEqual(rows, [])

    def test_cli_clean_and_report_and_no_input_change(self):
        self.write("title,isbn,publisher\n  Book   A ,978-0-306-40615-7,Press\n")
        original = self.source.read_bytes()
        report = self.root / "report.json"
        cleaned = self.root / "cleaned.csv"
        result = self.cli("--report", str(report), "--cleaned", str(cleaned))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(report.read_text())["summary"]["errors"], 0)
        with cleaned.open(newline="", encoding="utf-8") as handle:
            self.assertEqual(list(csv.DictReader(handle)), [
                {"title": "Book A", "isbn": "9780306406157", "publisher": "Press"}])
        self.assertEqual(self.source.read_bytes(), original)
        # Existing files must not be overwritten.
        result = self.cli("--report", str(report))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.source.read_bytes(), original)

    def test_cli_findings_exit_one_and_json_stdout(self):
        self.write("title,isbn\nBook,invalid\n")
        result = self.cli()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["summary"]["errors"], 1)

    def test_cli_format_error_exit_two(self):
        self.write("other,isbn\nBook,9780306406157\n")
        result = self.cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("Required columns", result.stderr)

    def test_cli_rejects_colliding_output_paths(self):
        self.write("title,isbn\nBook,9780306406157\n")
        original = self.source.read_bytes()
        result = self.cli("--cleaned", str(self.source))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.source.read_bytes(), original)
        target = self.root / "same"
        result = self.cli("--report", str(target), "--cleaned", str(target))
        self.assertEqual(result.returncode, 2)
        self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
