# Changelog

## 1.2.0

- Local CSV catalog audit with structured JSON reports and stable finding codes.
- Required title and ISBN checks, optional publisher warnings, and ISBN-10/13 equivalent duplicate detection.
- UTF-8 BOM support, bilingual headers and explicit comma, semicolon or tab delimiters.
- Optional normalized CSV preserving all rows and additional fields; output files are never overwritten.
- Bilingual user guide, illustrative CSV and project roadmap.
- Additional regression tests for catalog parsing, audit output and CLI safety.

## 1.1.0

- ISBN-10 and ISBN-13 checksum validation.
- Unicode and whitespace normalization.
- Duplicate ISBN reporting across equivalent ISBN-10 and ISBN-13 values.
- CSV-to-JSON conversion.
- Preliminary Shopify draft product mapping.
- Bilingual documentation and unit tests.
