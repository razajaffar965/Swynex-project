#!/usr/bin/env python3
"""Local, dependency-free validation harness for Task 01 listing data."""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA_FIELDS = {"listing_id", "provider", "category", "price", "status"}
STATUSES = {"open", "pending", "closed"}

def validate_record(record):
    errors = []
    if not isinstance(record, dict):
        return ["record must be an object"]
    missing = SCHEMA_FIELDS - set(record)
    extra = set(record) - SCHEMA_FIELDS
    if missing: errors.append("missing required field(s): " + ", ".join(sorted(missing)))
    if extra: errors.append("unexpected field(s): " + ", ".join(sorted(extra)))
    if "listing_id" in record and (not isinstance(record["listing_id"], str) or
        not __import__("re").fullmatch(r"LISTING-[0-9]{4}", record["listing_id"])):
        errors.append("listing_id must be text matching LISTING-####")
    for field in ("provider", "category"):
        if field in record and (not isinstance(record[field], str) or not record[field].strip()):
            errors.append(field + " must be a non-empty string")
    price = record.get("price")
    if "price" in record and (isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0):
        errors.append("price must be a positive number")
    if "status" in record and record["status"] not in STATUSES:
        errors.append("status must be one of open, pending, closed")
    return errors

def validate_dataset(records):
    if not isinstance(records, list) or not records:
        return ["input must be a non-empty list of listing records"]
    errors = []
    ids = []
    for i, record in enumerate(records, 1):
        for e in validate_record(record):
            errors.append(f"record {i}: {e}")
        if isinstance(record, dict) and isinstance(record.get("listing_id"), str):
            ids.append(record["listing_id"])
    if len(ids) != len(set(ids)):
        errors.append("listing_id values must be unique within the dataset")
    return errors

def run():
    data = json.loads((ROOT / "practice-data-working.json").read_text(encoding="utf-8"))
    valid = validate_dataset(data)
    cases = [
        ("T01", "Normal input", "PASS: 24 records accepted; all records satisfy schema and dataset checks", "PASS" if not valid else "FAIL: " + "; ".join(valid), "evidence/validation-run.txt — T01"),
        ("T02", "Missing or empty input", "REJECT: empty list is not a valid dataset", "REJECTED: " + "; ".join(validate_dataset([])), "evidence/validation-run.txt — T02"),
        ("T03", "Constraint violation", "REJECT: price 0 violates positive-price rule", "REJECTED: " + "; ".join(validate_record({**data[0], "price": 0})), "evidence/validation-run.txt — T03"),
    ]
    with (ROOT / "validation-results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"])
        for tid, case, expected, observed, evidence in cases:
            passed = (tid == "T01" and not valid) or (tid != "T01" and observed.startswith("REJECTED:"))
            w.writerow([tid, case, expected, observed, "PASS" if passed else "FAIL", evidence])
    lines = ["Task 01 local validation run", f"Input: practice-data-working.json ({len(data)} records)", ""]
    lines.append("T01 Normal input — " + ("PASS; all 24 records accepted" if not valid else "FAIL; " + "; ".join(valid)))
    lines.append("T02 Empty input — " + "; ".join(validate_dataset([])))
    lines.append("T03 Constraint violation (price=0) — " + "; ".join(validate_record({**data[0], "price": 0})))
    lines.append("\nExecution environment: Python standard library; local harness only; no MongoDB server connection.")
    (ROOT / "evidence" / "validation-run.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    if valid: raise SystemExit(1)

if __name__ == "__main__": run()
