"""Clean messy sales data into an analysis-ready file.

Standardises customer names and cities, converts amounts to numbers,
parses mixed date formats to ISO dates, and removes duplicates.
"""

import csv
import re
from datetime import datetime

INPUT_FILE = "messy sales data.csv"
OUTPUT_FILE = "clean sales data.csv"
DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%Y/%m/%d", "%b %d %Y")


def clean_amount(value):
    digits = re.sub(r"[^0-9.]", "", value)
    return float(digits) if digits else 0.0


def clean_date(value):
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(value.strip(), fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""


def main():
    with open(INPUT_FILE, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    cleaned = []
    seen = set()
    duplicates = 0
    for row in rows:
        record = {
            "customer": row["customer"].strip().title(),
            "city": row["city"].strip().title(),
            "amount_ngn": f"{clean_amount(row['amount']):.2f}",
            "date": clean_date(row["date"]),
        }
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        cleaned.append(record)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["customer", "city", "amount_ngn", "date"])
        writer.writeheader()
        writer.writerows(cleaned)

    print(f"Rows read: {len(rows)}")
    print(f"Duplicates removed: {duplicates}")
    print(f"Clean rows written: {len(cleaned)} to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
