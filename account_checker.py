"""Validate Apex account CSV rows."""

from collections.abc import Iterable, Mapping

REQUIRED_COLUMNS = ("account_id", "display_name", "platform")


def validate_accounts(rows: Iterable[Mapping[str, object]]) -> dict:
    """Return a validation report for rows from a CSV DictReader."""
    fieldnames = getattr(rows, "fieldnames", None)
    records = list(rows)

    if fieldnames is None and records:
        fieldnames = records[0].keys()
    columns = set(fieldnames or ())
    errors = [f"Missing required column: {column}" for column in REQUIRED_COLUMNS if column not in columns]

    seen_ids: set[str] = set()
    for row_number, row in enumerate(records, start=2):
        for column in REQUIRED_COLUMNS:
            if column not in columns:
                continue
            value = row.get(column)
            if value is None or not str(value).strip():
                errors.append(f"Row {row_number}: {column} is blank")

        if "account_id" in columns:
            account_id = row.get("account_id")
            if account_id is not None and str(account_id).strip():
                account_id = str(account_id)
                if account_id in seen_ids:
                    errors.append(f"Row {row_number}: duplicate account_id {account_id!r}")
                else:
                    seen_ids.add(account_id)

    return {"valid": not errors, "rows": len(records), "errors": errors}
