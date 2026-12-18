# Apex account CSV checker

Check a local Apex account CSV for missing fields, blank values, and duplicate account IDs, then print a JSON validation report. This is useful for catching malformed account lists before using them elsewhere.

Requires Python 3.10 or later. The checker uses only the Python standard library.

Create `accounts.csv`:

```csv
account_id,display_name,platform
123,PlayerOne,PC
```

Run:

```sh
python entry.py --input accounts.csv
```

Sample output:

```json
{"valid":true,"rows":1,"errors":[]}
```

## CSV format

The header must include `account_id`, `display_name`, and `platform`. Each data row needs a nonblank value in all three columns. Extra columns are ignored. Account IDs are compared exactly as written: whitespace and letter case are not normalized for duplicate checks.

The input is read as UTF-8, with an optional UTF-8 BOM. CSV parsing is strict. A file or parsing error is written to stderr and exits with status 1. Validation errors appear in the JSON report on stdout; they do not change the command's exit status.

## CLI

`--input` is required and takes the path to the CSV file. The JSON report contains `valid` (a boolean), `rows` (the number of data rows), and `errors` (a list of validation messages).

<!-- refreshed: 2026-12-18 -->
