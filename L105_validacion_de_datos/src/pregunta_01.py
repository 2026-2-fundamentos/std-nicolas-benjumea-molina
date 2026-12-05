import json
import re
from pathlib import Path

import pandas as pd


def main():
    activity = Path(__file__).resolve().parents[1]
    frame = pd.read_csv(
        activity / "data" / "ventas.csv.gz",
        compression="gzip",
        dtype=str,
        keep_default_na=False,
    )
    frame.columns = [
        str(column).replace("\ufeff", "").strip().lower().replace(" ", "_")
        for column in frame.columns
    ]
    required = [
        "supplier_id", "supplier", "country", "city", "purchase_date",
        "amount", "discount", "weight", "units", "unit_price", "contact_email",
    ]
    missing_columns = sorted(set(required) - set(frame.columns))
    unexpected_columns = sorted(set(frame.columns) - set(required))
    normalized = frame.apply(lambda column: column.astype(str).str.strip())
    missing = normalized.eq("") | normalized.eq("N/A")
    duplicate_ids = normalized["supplier_id"].duplicated(keep=False) & normalized["supplier_id"].ne("")
    email_valid = normalized["contact_email"].str.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+")
    unit_values = pd.to_numeric(normalized["units"], errors="coerce")
    invalid_units = unit_values.notna() & ((unit_values <= 0) | (unit_values % 1 != 0))
    report = {
        "row_count": int(len(frame)),
        "column_count": int(len(frame.columns)),
        "missing_required_columns": missing_columns,
        "unexpected_columns": unexpected_columns,
        "duplicate_row_count": int(normalized.duplicated().sum()),
        "duplicate_supplier_id_row_count": int(duplicate_ids.sum()),
        "missing_value_count_by_column": {
            column: int(missing[column].sum()) for column in frame.columns
        },
        "invalid_email_count": int((~email_valid).sum()),
        "invalid_unit_count": int(invalid_units.sum()),
        "country_values": sorted(frame["country"].unique().tolist()),
    }
    output = activity / "submission" / "data_quality_report.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return report
