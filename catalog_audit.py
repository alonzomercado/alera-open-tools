"""Audit publishing CSV catalogs without changing the input or sending data online."""
import argparse
import csv
import json
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from isbn_validator import is_valid_isbn

ALIASES = {
    "title": "title", "titulo": "title", "título": "title",
    "isbn": "isbn",
    "publisher": "publisher", "editorial": "publisher",
}
DELIMITERS = {"comma": ",", "semicolon": ";", "tab": "\t"}


class CatalogFormatError(ValueError):
    """A CSV cannot be parsed into an unambiguous catalog."""


def _text(value):
    return unicodedata.normalize("NFC", " ".join(value.split()))


def _compact_isbn(value):
    return value.replace(" ", "").replace("-", "").upper()


def canonical_isbn(value):
    """Return the ISBN-13 equivalent of a valid ISBN, or None if invalid."""
    value = _compact_isbn(_text(value))
    if not is_valid_isbn(value):
        return None
    if len(value) == 13:
        return value
    prefix = "978" + value[:9]
    check = (-sum(int(c) * (1 if i % 2 == 0 else 3)
                  for i, c in enumerate(prefix))) % 10
    return prefix + str(check)


def _headers(raw):
    headers = []
    seen = set()
    for value in raw:
        name = unicodedata.normalize("NFC", value.strip())
        key = name.casefold()
        canonical = ALIASES.get(key, name)
        if not name:
            raise CatalogFormatError("Empty column name / Nombre de columna vacío")
        if canonical.casefold() in seen:
            raise CatalogFormatError(
                f"Ambiguous/duplicate column / Columna ambigua o duplicada: {name}")
        seen.add(canonical.casefold())
        headers.append(canonical)
    missing = sorted({"title", "isbn"} - set(headers))
    if missing:
        raise CatalogFormatError(
            "Required columns missing / Faltan columnas obligatorias: " + ", ".join(missing))
    return headers


def audit_catalog(source, delimiter=","):
    """Read a UTF-8 CSV path; return (JSON-ready report, header names, cleaned rows).

    Row numbers identify logical data records (first record = 1), not physical
    file line numbers; embedded newlines in quoted fields are supported.
    """
    if delimiter not in DELIMITERS.values():
        raise ValueError("Unsupported delimiter")
    try:
        with open(source, encoding="utf-8-sig", newline="") as handle:
            reader = csv.reader(handle, delimiter=delimiter, strict=True)
            raw = next(reader, None)
            if not raw:
                raise CatalogFormatError("Empty CSV / CSV vacío")
            headers = _headers(raw)
            findings = []
            cleaned = []
            groups = defaultdict(list)
            for record, values in enumerate(reader, 1):
                if len(values) != len(headers):
                    raise CatalogFormatError(
                        f"Record {record}: expected {len(headers)} fields, "
                        f"found {len(values)} / Número de campos incorrecto")
                row = dict(zip(headers, values))
                for field in ("title", "isbn", "publisher"):
                    if field in row:
                        row[field] = _text(row[field])

                def issue(code, field, severity="error"):
                    findings.append({
                        "record": record, "field": field, "code": code,
                        "severity": severity,
                    })

                if not row["title"]:
                    issue("missing_title", "title")
                if not row["isbn"]:
                    issue("missing_isbn", "isbn")
                else:
                    isbn13 = canonical_isbn(row["isbn"])
                    if isbn13 is None:
                        issue("invalid_isbn", "isbn")
                    else:
                        row["isbn"] = _compact_isbn(row["isbn"])
                        groups[isbn13].append(record)
                if "publisher" in row and not row["publisher"]:
                    issue("missing_publisher", "publisher", "warning")
                cleaned.append(row)
    except csv.Error as exc:
        raise CatalogFormatError(f"Malformed CSV / CSV inválido: {exc}") from exc

    duplicate_groups = []
    for isbn, records in sorted(groups.items()):
        if len(records) > 1:
            duplicate_groups.append({"isbn13": isbn, "records": records})
            for record in records:
                findings.append({
                    "record": record, "field": "isbn", "code": "duplicate_isbn",
                    "severity": "error",
                })
    findings.sort(key=lambda item: (item["record"], item["field"], item["code"]))
    counts = Counter(item["code"] for item in findings)
    affected = {item["record"] for item in findings}
    report = {
        "schema_version": 1,
        "summary": {
            "records": len(cleaned),
            "records_with_findings": len(affected),
            "records_without_findings": len(cleaned) - len(affected),
            "errors": sum(item["severity"] == "error" for item in findings),
            "warnings": sum(item["severity"] == "warning" for item in findings),
            "duplicate_groups": len(duplicate_groups),
            "findings_by_code": dict(sorted(counts.items())),
        },
        "findings": findings,
        "duplicate_groups": duplicate_groups,
    }
    return report, headers, cleaned


def write_cleaned(path, headers, rows, delimiter=","):
    """Create a new CSV; never overwrite an existing file."""
    with open(path, "x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, headers, delimiter=delimiter)
        writer.writeheader()
        writer.writerows(rows)


def _check_outputs(source, outputs):
    paths = [Path(source).resolve()]
    for output in outputs:
        if output is None:
            continue
        path = Path(output).resolve()
        if path in paths:
            raise ValueError("Input and output paths must differ / Las rutas deben ser distintas")
        if Path(output).exists() or Path(output).is_symlink():
            raise FileExistsError(f"Output already exists / El archivo ya existe: {output}")
        paths.append(path)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Audit a publishing CSV / Audita un catálogo editorial CSV")
    parser.add_argument("source", help="Input CSV / CSV de entrada")
    parser.add_argument("--delimiter", choices=DELIMITERS, default="comma")
    parser.add_argument("--report", help="New JSON report path (otherwise stdout)")
    parser.add_argument("--cleaned", help="Optional new normalized CSV path")
    args = parser.parse_args(argv)
    delimiter = DELIMITERS[args.delimiter]
    try:
        _check_outputs(args.source, [args.report, args.cleaned])
        report, headers, rows = audit_catalog(args.source, delimiter)
        output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.report:
            with open(args.report, "x", encoding="utf-8") as handle:
                handle.write(output)
        else:
            print(output, end="")
        if args.cleaned:
            write_cleaned(args.cleaned, headers, rows, delimiter)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Catalog audit / Auditoría: {exc}", file=sys.stderr)
        return 2
    return 1 if report["findings"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
