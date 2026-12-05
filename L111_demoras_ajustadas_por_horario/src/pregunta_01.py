from pathlib import Path

import pandas as pd


def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame]:
    activity = Path(__file__).resolve().parents[1]
    data = pd.read_csv(activity / "data" / "flights_by_carrier_day_hour.csv.gz", compression="gzip")
    national = data.groupby("scheduled_departure_hour", as_index=False)[
        ["operated_flights", "delayed_departure_15_flights"]
    ].sum()
    national = national.set_index("scheduled_departure_hour").reindex(range(24), fill_value=0)
    national["delay_rate"] = national["delayed_departure_15_flights"].div(
        national["operated_flights"].replace(0, pd.NA)
    ).fillna(0)
    hourly = national.reset_index()[[
        "scheduled_departure_hour", "operated_flights",
        "delayed_departure_15_flights", "delay_rate",
    ]]

    data = data.merge(
        national["delay_rate"].rename("national_hourly_rate"),
        left_on="scheduled_departure_hour", right_index=True,
    )
    data["expected_delayed_flights"] = data["operated_flights"] * data["national_hourly_rate"]
    carriers = data.groupby("reporting_airline").agg(
        operated_flights=("operated_flights", "sum"),
        delayed_departure_15_flights=("delayed_departure_15_flights", "sum"),
        expected_delayed_flights=("expected_delayed_flights", "sum"),
    ).reset_index()
    carriers = carriers.loc[carriers["operated_flights"] >= 100_000].copy()
    carriers["delay_rate"] = carriers["delayed_departure_15_flights"] / carriers["operated_flights"]
    carriers["observed_to_expected_ratio"] = carriers["delayed_departure_15_flights"] / carriers["expected_delayed_flights"]
    carriers["crude_rank"] = carriers["delay_rate"].rank(method="min", ascending=False).astype(int)
    carriers["adjusted_rank"] = carriers["observed_to_expected_ratio"].rank(method="min", ascending=False).astype(int)
    carriers = carriers.sort_values("adjusted_rank").reset_index(drop=True)
    carriers = carriers[[
        "reporting_airline", "operated_flights", "delayed_departure_15_flights",
        "delay_rate", "expected_delayed_flights", "observed_to_expected_ratio",
        "crude_rank", "adjusted_rank",
    ]]

    submission = activity / "submission"
    submission.mkdir(parents=True, exist_ok=True)
    hourly.to_csv(submission / "hourly_delay_rates.csv", index=False)
    carriers.to_csv(submission / "carrier_adjusted_delays.csv", index=False)
    return hourly, carriers
