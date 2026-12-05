import re
from pathlib import Path

import pandas as pd


def pregunta_01():
    source = Path(__file__).resolve().parents[1] / "data" / "clusters_report.txt"
    lines = source.read_text(encoding="utf-8").splitlines()
    starts = re.compile(r"^\s*(\d+)\s+(\d+)\s+(\d+,\d+)\s*%\s*(.*)$")
    records = []
    current = None
    for line in lines:
        match = starts.match(line)
        if match:
            if current is not None:
                records.append(current)
            current = [int(match.group(1)), int(match.group(2)), float(match.group(3).replace(",", ".")), match.group(4).strip()]
        elif current is not None and line.strip():
            current[3] += " " + line.strip()
    if current is not None:
        records.append(current)

    rows = []
    for cluster, count, percentage, keywords in records:
        keywords = re.sub(r"\s+", " ", keywords).strip()
        keywords = re.sub(r"\.$", "", keywords)
        rows.append((cluster, count, percentage, keywords))
    return pd.DataFrame(rows, columns=[
        "cluster", "cantidad_de_palabras_clave",
        "porcentaje_de_palabras_clave", "principales_palabras_clave",
    ])
