import csv
import json
from pathlib import Path

ACTIVITY_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = ACTIVITY_DIR / "data" / "drivers.csv"
OUTPUT_FILE = ACTIVITY_DIR / "submission" / "drivers.json"


def main():
    with DATA_FILE.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source)
        fields = ("driverId", "name", "certified", "wage-plan")
        records = [{field: row[field] for field in fields} for row in rows]
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return records


if __name__ == "__main__":
    main()
