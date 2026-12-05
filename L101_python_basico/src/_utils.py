import csv
import gzip
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "data.csv.gz"


def rows():
    with gzip.open(DATA_FILE, "rt", encoding="utf-8-sig", newline="") as source:
        return list(csv.reader(source, delimiter="\t"))


def metrics(text):
    return [(key, int(value)) for key, value in (part.split(":") for part in text.split(","))]
