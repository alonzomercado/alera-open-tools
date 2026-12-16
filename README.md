# Alera Open Tools

Open-source Python utilities for independent publishing, cultural organizations and the creative industries. Built for practical, transparent workflows with local data. / Herramientas abiertas en Python para editoriales independientes, organizaciones culturales e industrias creativas. Diseñadas para flujos prácticos y transparentes con datos locales.

## Quick start / Inicio rápido

Use Python 3.11–3.13 (CI matrix); no third-party dependencies. Earlier Python 3.9+ versions may work but are not covered by CI. / Utiliza Python 3.11–3.13 (matriz de pruebas automáticas), sin dependencias externas. Las versiones anteriores desde 3.9 podrían funcionar, pero no están cubiertas por las pruebas automáticas.

```sh
git clone https://github.com/alonzomercado/alera-open-tools.git
cd alera-open-tools
python isbn_validator.py 9780306406157
python -m unittest -v
python catalog_audit.py examples/catalog_review.csv
python -c "from catalog_tools import csv_to_json; csv_to_json('examples/catalog.csv', 'catalog.json')"
```

The sample audit intentionally reports catalog problems rather than silently correcting or removing records. / La auditoría de ejemplo contiene observaciones deliberadas y no elimina ni corrige datos en silencio.

## Tools / Herramientas

- [Editorial catalog audit / Auditoría de catálogos editoriales](docs/catalog-audit.md) — reports missing fields, invalid and equivalent duplicate ISBNs; optionally exports a normalized copy. / Detecta campos faltantes, ISBN inválidos y duplicados equivalentes; permite exportar una copia normalizada.
- [ISBN validation / Validación ISBN](docs/isbn-validator.md)
- [Catalog normalization, duplicate detection, conversion and Shopify draft mapping / Normalización, duplicados, conversión y mapeo preliminar Shopify](docs/catalog-tools.md)

ISBN validation checks syntax and checksum only, not registration. Shopify mapping is preliminary and must be reviewed against the current import template. No live store integration is included.

La validación ISBN no acredita registro. El mapeo Shopify es preliminar y debe revisarse contra la plantilla vigente. No hay conexión con tiendas reales.

## Roadmap / Hoja de ruta

See the [project roadmap](docs/roadmap.md) for planned work in e-commerce, accessibility and usability. / Consulta la [hoja de ruta](docs/roadmap.md) para conocer las propuestas de desarrollo en comercio electrónico, accesibilidad y facilidad de uso.

## Contributing / Contribuciones

See [CONTRIBUTING.md](CONTRIBUTING.md). Examples use illustrative records and public checksum examples, not customer data. / Los ejemplos no contienen datos de clientes.

## License / Licencia

[MIT](LICENSE).
