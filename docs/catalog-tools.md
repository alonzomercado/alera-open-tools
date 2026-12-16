# Catalog tools / Herramientas de catálogo

Python 3.9+. Import functions from catalog_tools.py.

- clean(row): normalize Unicode and whitespace / normaliza Unicode y espacios.
- duplicates(rows): report zero-based row indices sharing a valid ISBN, including equivalent ISBN-10/13 / detecta coincidencias por ISBN válido.
- csv_to_json(source, target): convert UTF-8 CSV to JSON / convierte CSV a JSON.
- shopify_row(row): produce a minimal draft product mapping / genera un registro preliminar para Shopify.

Expected input keys: title, isbn, publisher. Review mappings against the current Shopify import template before use. No live Shopify connection, inventory or pricing updates are performed. / Revisar contra la plantilla vigente de Shopify. No modifica tiendas, inventario ni precios.

Run tests / Ejecutar pruebas: python -m unittest -v
