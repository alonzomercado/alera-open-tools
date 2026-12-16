# Catalog audit / Auditoría de catálogos

## English

Use this tool before importing a book catalog into an online store or another editorial system. It runs locally with no third-party dependencies. Use Python 3.11–3.13 (CI matrix); earlier 3.9+ versions may work but are not covered by CI.

### Prepare your file

Export your spreadsheet as **UTF-8 CSV** (a UTF-8 BOM is accepted). Use a header row, one record per book or edition, and these fields:

| Field | Requirement |
|---|---|
| `title` | Required; Spanish aliases `titulo` and `título` are accepted. |
| `isbn` | Required; ISBN-10 or ISBN-13, including common spaces and hyphens. |
| `publisher` | Optional; Spanish alias `editorial` accepted. Empty values produce a warning if the column exists. |
| Other fields | Preserved in the normalized copy; not validated. |

Known headers are recognized without case sensitivity or surrounding spaces. Unknown column names are trimmed and Unicode-normalized. Ambiguous header aliases, duplicate or empty headers, missing required columns, and records with too many or too few fields are rejected. Quote fields that contain delimiters or newlines.

### Run the audit

```sh
python catalog_audit.py examples/catalog_review.csv
python catalog_audit.py examples/catalog_review.csv --report report.json --cleaned cleaned.csv
python catalog_audit.py my_catalog.csv --delimiter semicolon
python catalog_audit.py my_catalog.tsv --delimiter tab
```

Do not reuse an existing output filename. The tool refuses to overwrite it, including the input. The optional normalized CSV preserves **every record**, its order, and additional data fields; no duplicates are deleted and no ISBN is invented or automatically repaired. In recognized metadata fields, whitespace is collapsed, Unicode is normalized to NFC, and valid ISBNs are compacted while retaining their ISBN-10 or ISBN-13 length.

The JSON report contains a summary, findings by record, and equivalent ISBN duplicate groups. Record numbers start at 1 after the header, regardless of physical line breaks inside quoted cells. The report may contain ISBNs, and the cleaned file contains catalog data; keep both private when appropriate.

| Finding code | Meaning |
|---|---|
| `missing_title` | The title is blank. |
| `missing_isbn` | The ISBN is blank. |
| `invalid_isbn` | The syntax or checksum is invalid. |
| `duplicate_isbn` | Multiple records have the same valid ISBN, including equivalent ISBN-10/13 values. Review before merging. |
| `missing_publisher` | The optional publisher column exists but this value is blank. |

The process exits with **0** for a catalog without findings, **1** for any errors or warnings (a report is still generated), and **2** for a file, encoding, format, or output error. A header-only file with valid columns is accepted as an empty catalog. If writing one of several outputs fails, an earlier output may still exist; do not assume that a failed run removed any file.

ISBN validation does not establish registration, ownership, or book availability. Duplicate findings are review signals, not instructions to delete records. The normalized copy is not a certified store-import file. If using untrusted CSVs, open or import them as text and avoid evaluating formulas in a spreadsheet.

## Español

Utiliza esta herramienta para revisar tu catálogo de libros antes de importarlo a una tienda o a otro sistema editorial. Funciona localmente, sin instalar dependencias externas. Utiliza Python 3.11–3.13 (matriz de pruebas automáticas); las versiones anteriores desde 3.9 podrían funcionar, pero no están cubiertas por esas pruebas.

1. Exporta tu hoja de cálculo como **CSV UTF-8**.
2. Incluye encabezados `título` (o `title`), `ISBN` y, opcionalmente, `editorial` (o `publisher`). Puedes conservar otras columnas.
3. Ejecuta:

   ```sh
   python catalog_audit.py mi_catalogo.csv --report informe.json --cleaned catalogo_revisado.csv
   ```

   Si tu archivo usa punto y coma, agrega `--delimiter semicolon`; para tabulaciones, `--delimiter tab`.
4. Consulta el resumen y los registros con observaciones en el archivo JSON. La numeración comienza en 1 después del encabezado. Corrige los registros en el sistema de origen y vuelve a ejecutar la revisión.

Los archivos de salida deben tener **nombres nuevos**. El original no cambia. La copia conserva todos los registros, incluso los duplicados e inválidos; normaliza espacios, Unicode y el formato de los ISBN válidos, pero no inventa datos ni corrige dígitos. Las columnas adicionales se conservan sin validar. Los encabezados reconocidos pasan a los nombres canónicos en inglés.

Las observaciones indican títulos o ISBN faltantes, ISBN inválidos, coincidencias entre ISBN-10 e ISBN-13 equivalentes y editoriales faltantes si existe esa columna. Los duplicados requieren revisión humana; no deben eliminarse automáticamente. Si el formato del CSV es ambiguo o hay un número incorrecto de campos, se rechaza la lectura.

Códigos de salida: **0** sin observaciones, **1** con observaciones (el informe se genera), **2** error de archivo, formato o escritura. Un archivo que sólo tiene encabezados válidos representa un catálogo vacío. Si falla una segunda escritura, una salida anterior puede permanecer.

La herramienta comprueba la sintaxis y el dígito de control del ISBN; no acredita su registro o titularidad. No conecta con una tienda ni garantiza la importación. No subas catálogos privados, credenciales ni reportes con datos sensibles al repositorio. Si un CSV procede de una fuente no confiable, impórtalo como texto sin evaluar fórmulas.

## Example / Ejemplo

The fictional [sample catalog](../examples/catalog_review.csv) contains six records: formatting variations, a duplicate ISBN pair, an invalid checksum, missing metadata and a valid record. The report deliberately contains findings so you can see how the tool works. / El catálogo ficticio contiene seis registros y observaciones deliberadas para demostrar la herramienta.
