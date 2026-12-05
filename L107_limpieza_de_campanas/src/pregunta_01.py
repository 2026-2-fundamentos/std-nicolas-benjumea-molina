from pathlib import Path

import pandas as pd


def clean_campaign_data():
    activity = Path(__file__).resolve().parents[1]
    files = sorted((activity / "data").glob("bank-marketing-campaing-*.csv.gz"))
    frames = [pd.read_csv(path, compression="gzip") for path in files]
    data = pd.concat(frames, ignore_index=True).sort_values("client_id").reset_index(drop=True)
    data = data.drop(columns=[column for column in data if column.startswith("Unnamed:")])

    client = data[["client_id", "age", "job", "marital", "education", "credit_default", "mortgage"]].copy()
    client["job"] = client["job"].str.replace(".", "", regex=False).str.replace("-", "_", regex=False)
    client["education"] = client["education"].str.replace(".", "_", regex=False).replace("unknown", pd.NA)
    for column in ["credit_default", "mortgage"]:
        client[column] = client[column].eq("yes").astype(int)

    campaign = data[["client_id", "number_contacts", "contact_duration", "previous_campaign_contacts", "previous_outcome", "campaign_outcome", "month", "day"]].copy()
    campaign["previous_outcome"] = campaign["previous_outcome"].eq("success").astype(int)
    campaign["campaign_outcome"] = campaign["campaign_outcome"].eq("yes").astype(int)
    month_numbers = {name: number for number, name in enumerate(
        ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1
    )}
    dates = pd.to_datetime({"year": 2022, "month": data["month"].str.lower().map(month_numbers), "day": pd.to_numeric(data["day"])})
    campaign["last_contact_date"] = dates.dt.strftime("%Y-%m-%d")
    campaign = campaign.drop(columns=["month", "day"])

    economics = data[["client_id", "cons_price_idx", "euribor_three_months"]].copy()
    submission = activity / "submission"
    submission.mkdir(parents=True, exist_ok=True)
    client.to_csv(submission / "client.csv", index=False)
    campaign.to_csv(submission / "campaign.csv", index=False)
    economics.to_csv(submission / "economics.csv", index=False)
    return client, campaign, economics
