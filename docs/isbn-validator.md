# ISBN Validator / Validador ISBN

Python 3.9+, no external dependencies / Sin dependencias externas.

```sh
python isbn_validator.py 9780306406157
python -m unittest -v
```

The validator checks ISBN-10 and ISBN-13 syntax and checksums. It does not verify assignment, ownership, registration or book availability. Exit status is 0 when all inputs pass, otherwise 1.

El validador comprueba la sintaxis y el dígito de control de ISBN-10 e ISBN-13. No verifica asignación, titularidad, registro ni disponibilidad de libros. Devuelve código 0 si todos los valores son válidos y 1 en caso contrario.

Examples are public checksum examples, not customer catalog records. / Los ejemplos son valores de prueba, no registros de clientes.
