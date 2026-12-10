# Handover Guide — Task 01: Design Data Model

## What to hand over
Submit the complete folder or its ZIP archive. The reviewer should receive:
1. MongoDB schema (`listing.schema.mongodb.json`).
2. Working dataset (`practice-data-working.json`) and the supplied dictionary copy.
3. Executable validation harness (`validate_listings.py`).
4. Completed validation template (`validation-results.csv`) and run evidence (`evidence/validation-run.txt`).
5. README with workflow, assumptions, limitations and reproduction steps.

## Step-by-step handover
1. Keep the supplied original files unchanged. This package contains a separate working JSON copy.
2. Open `README.md` and `HANDOVER_GUIDE.md` first; explain the project is a fictional/synthetic exercise.
3. Show the schema file and explain the five required listing fields and validation rules.
4. Run `python validate_listings.py` from this folder. Demonstrate the 24-row normal test and the two rejection tests.
5. Open `validation-results.csv`; point to expected result, observed result, PASS/FAIL and evidence location for T01–T03.
6. Open `evidence/validation-run.txt` to show the recorded terminal output.
7. State clearly: the schema is designed for MongoDB, but no live MongoDB server was connected or tested in this exercise.
8. Share the ZIP or repository folder using the submission channel specified by your internship supervisor. Verify the link works before sending.

## Optional: apply validator to a local MongoDB database
In `mongosh`, create the collection using the schema's `$jsonSchema` value:
```javascript
const schema = /* paste the "$jsonSchema" object from listing.schema.mongodb.json */;
db.createCollection("listings", {
  validator: schema,
  validationLevel: "strict",
  validationAction: "error"
});
db.listings.createIndex({ listing_id: 1 }, { unique: true });
```
Then import the working JSON with MongoDB Database Tools (`mongoimport`) into the local practice database. Use a local/sandbox database only. Do not use production or real account data.

## Reviewer-facing summary
The deliverable defines one `listings` collection, preserves `listing_id` as text, validates required fields and types, rejects non-positive prices and unsupported statuses, and provides reproducible local test evidence. `price` has no currency/unit in the source, so none has been assumed.
