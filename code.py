import csv
import sys
from datetime import datetime

def infer_type(values):
    is_int = True
    is_float = True
    is_date = True

    for v in values:
        v = v.strip()
        if v == "":
            continue
        if is_int:
            try:
                int(v)
            except:
                is_int = False
        if is_float:
            try:
                float(v)
            except:
                is_float = False
        if is_date:
            try:
                datetime.fromisoformat(v)
            except:
                is_date = False

    if is_int:
        return "INTEGER"
    if is_float:
        return "FLOAT"
    if is_date:
        return "DATE"
    return "TEXT"

def infer_schema(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames
        data = {col: [] for col in columns}

        for row in reader:
            for col in columns:
                data[col].append(row[col])

    schema = {}
    for col in columns:
        schema[col] = infer_type(data[col])

    return schema

if __name__ == "__main__":
    file_path = sys.argv[1]
    schema = infer_schema(file_path)
    for col, dtype in schema.items():
        print(f"{col}: {dtype}")
