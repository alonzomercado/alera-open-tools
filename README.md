# Alera Open Tools

Open-source Python utilities for independent publishing and creative industries. / Herramientas abiertas en Python para editoriales independientes e industrias creativas.

## Quick start / Inicio rápido

Requires Python 3.9+; no third-party dependencies. / Requiere Python 3.9+, sin dependencias externas.

```sh
git clone https://github.com/alonzomercado/alera-open-tools.git
cd alera-open-tools
python isbn_validator.py 9780306406157
python -m unittest -v
python -c "from catalog_tools import csv_to_json; csv_to_json('examples/catalog.csv', 'catalog.json')"
```

## Tools / Herramientas

- [ISBN validation / Validación ISBN](docs/isbn-validator.md)
- [Catalog normalization, duplicate detection, conversion and Shopify draft mapping / Normalización, duplicados, conversión y mapeo preliminar Shopify](docs/catalog-tools.md)

ISBN validation checks syntax and checksum only, not registration. Shopify mapping is preliminary and must be reviewed against the current import template. No live store integration is included.

La validación ISBN no acredita registro. El mapeo Shopify es preliminar y debe revisarse contra la plantilla vigente. No hay conexión con tiendas reales.

## Contributing / Contribuciones

See [CONTRIBUTING.md](CONTRIBUTING.md). Examples use illustrative records and public checksum examples, not customer data. / Los ejemplos no contienen datos de clientes.

## License / Licencia

[MIT](LICENSE).
