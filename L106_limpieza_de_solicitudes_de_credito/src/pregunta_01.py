from pathlib import Path

import pandas as pd


def pregunta_01():
    activity = Path(__file__).resolve().parents[1]
    frame = pd.read_csv(
        activity / "data" / "solicitudes_de_credito.csv.gz",
        compression="gzip",
        sep=None,
        engine="python",
        dtype=str,
    )
    frame = frame.drop(columns=[column for column in frame if column.startswith("Unnamed:")])

    text_columns = ["sexo", "tipo_de_emprendimiento", "idea_negocio", "barrio", "línea_credito"]
    for column in text_columns:
        frame[column] = (
            frame[column].str.lower().str.replace("-", " ", regex=False)
            .str.replace(r"\s+", " ", regex=True).str.strip()
        )
        frame[column] = frame[column].replace("", pd.NA)

    frame["estrato"] = pd.to_numeric(frame["estrato"], errors="coerce")
    frame["comuna_ciudadano"] = pd.to_numeric(frame["comuna_ciudadano"], errors="coerce")
    amount = frame["monto_del_credito"].fillna("").str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    amount = amount.str.replace(r"\.0+$", "", regex=True).str.replace(r"\D", "", regex=True)
    frame["monto_del_credito"] = pd.to_numeric(amount, errors="coerce")

    raw_dates = frame["fecha_de_beneficio"].astype(str).str.strip()
    dates = pd.to_datetime(raw_dates, format="%d/%m/%Y", errors="coerce")
    dates = dates.fillna(pd.to_datetime(raw_dates, format="%Y-%m-%d", errors="coerce"))
    dates = dates.fillna(pd.to_datetime(raw_dates, format="%Y/%m/%d", errors="coerce"))
    frame["fecha_de_beneficio"] = dates.dt.strftime("%Y-%m-%d")

    columns = [
        "sexo", "tipo_de_emprendimiento", "idea_negocio", "barrio", "estrato",
        "comuna_ciudadano", "fecha_de_beneficio", "monto_del_credito", "línea_credito",
    ]
    frame = frame[columns].dropna(subset=[column for column in columns if column != "comuna_ciudadano"])
    frame = frame.drop_duplicates().reset_index(drop=True)
    frame["estrato"] = frame["estrato"].astype(int)
    frame["monto_del_credito"] = frame["monto_del_credito"].astype("int64")

    output = activity / "submission" / "solicitudes_de_credito.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(output, sep=";", index=False)
    return frame
