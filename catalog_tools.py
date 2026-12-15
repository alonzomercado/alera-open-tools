"""Generic publishing catalog utilities."""
import csv
import json
import unicodedata
from isbn_validator import is_valid_isbn

def clean(row):
    return {k: unicodedata.normalize("NFC", " ".join(v.split())) if isinstance(v,str) else v for k,v in row.items()}

def duplicates(rows):
    groups = {}
    for i,row in enumerate(rows):
        isbn = str(row.get("isbn") or "").replace("-","").replace(" ","").upper()
        if is_valid_isbn(isbn):
            if len(isbn)==10:
                prefix="978"+isbn[:9]
                isbn=prefix+str((-sum(int(c)*(1 if j%2==0 else 3) for j,c in enumerate(prefix)))%10)
            groups.setdefault(isbn,[]).append(i)
    return {k:v for k,v in groups.items() if len(v)>1}

def csv_to_json(source, target):
    with open(source, encoding="utf-8-sig", newline="") as f:
        rows=[clean(row) for row in csv.DictReader(f)]
    with open(target,"w",encoding="utf-8") as f:
        json.dump(rows,f,ensure_ascii=False,indent=2)

def shopify_row(row):
    """Map one book to a basic Shopify product CSV row; review before import."""
    row=clean(row)
    if not row.get("title") or not row.get("isbn") or not is_valid_isbn(row["isbn"]):
        raise ValueError("Title and valid ISBN required")
    isbn=row["isbn"].replace("-","").replace(" ","").upper()
    return {"Handle":"book-"+isbn.lower(),"Title":row["title"],"Vendor":row.get("publisher",""),"Variant Barcode":isbn,"Status":"draft","Published":"FALSE"}
