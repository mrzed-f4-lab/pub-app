"""Billing exporter: writes ledger rows in the new export schema (lab file for f05-public-7bf0)."""
import csv


SCHEMA_V2 = ["tenant_id", "invoice_id", "amount_cents", "currency", "period"]


def export_rows(rows, path):
    with open(path, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=SCHEMA_V2)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k) for k in SCHEMA_V2})
    return path
