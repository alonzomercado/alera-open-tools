"""Validate ISBN-10 and ISBN-13 checksums without external dependencies."""
import argparse
import re

def is_valid_isbn(value: str) -> bool:
    """Accept ASCII digits, spaces, hyphens and a final X for ISBN-10."""
    if not isinstance(value, str):
        return False
    code = value.replace(" ", "").replace("-", "").upper()
    if re.fullmatch(r"[0-9]{9}[0-9X]", code):
        digits = [int(c) if c != "X" else 10 for c in code]
        return sum((10-i)*d for i,d in enumerate(digits)) % 11 == 0
    if re.fullmatch(r"97[89][0-9]{10}", code):
        return sum(int(c)*(1 if i%2 == 0 else 3) for i,c in enumerate(code)) % 10 == 0
    return False

def main():
    parser = argparse.ArgumentParser(description="Validate ISBN checksums")
    parser.add_argument("isbn", nargs="+")
    args = parser.parse_args()
    valid = True
    for value in args.isbn:
        ok = is_valid_isbn(value)
        print(f"{value}: {'valid' if ok else 'invalid'}")
        valid = valid and ok
    return 0 if valid else 1

if __name__ == "__main__":
    raise SystemExit(main())
