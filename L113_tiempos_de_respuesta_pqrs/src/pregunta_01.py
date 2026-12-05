from pathlib import Path

import numpy as np
import pandas as pd


def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    activity = Path(__file__).resolve().parents[1]
    frames = []
    for channel in ["letter", "web"]:
        source = activity / "data" / f"historical_requests_{channel}.csv.gz"
        frame = pd.read_csv(source, compression="gzip")
        frame = frame.drop_duplicates().copy()
        frame["channel"] = channel
        frame["in_date"] = pd.to_datetime(frame["in_date"])
        frame["out_date"] = pd.to_datetime(frame["out_date"], errors="coerce")
        frames.append(frame)
    data = pd.concat(frames, ignore_index=True)
    answered = data["out_date"].notna()
    data["calendar_days"] = (data["out_date"] - data["in_date"]).dt.days
    data["business_days"] = np.nan
    starts = (data.loc[answered, "in_date"] + pd.Timedelta(days=1)).to_numpy(dtype="datetime64[D]")
    ends = (data.loc[answered, "out_date"] + pd.Timedelta(days=1)).to_numpy(dtype="datetime64[D]")
    data.loc[answered, "business_days"] = np.busday_count(starts, ends)
    data["on_time"] = answered & data["business_days"].le(15)
    data["year"] = data["in_date"].dt.year

    channel_rows = []
    for channel in ["letter", "web"]:
        group = data.loc[data["channel"] == channel]
        channel_rows.append({
            "channel": channel,
            "requests": len(group),
            "answered": int(group["out_date"].notna().sum()),
            "pending": int(group["out_date"].isna().sum()),
            "median_business_days": group["business_days"].median(),
            "on_time_rate": group["on_time"].mean(),
        })
    channel_summary = pd.DataFrame(channel_rows)

    yearly_rows = []
    for (year, channel), group in data.groupby(["year", "channel"], sort=True):
        yearly_rows.append({
            "year": int(year),
            "channel": channel,
            "requests": len(group),
            "pending": int(group["out_date"].isna().sum()),
            "on_time_rate": group["on_time"].mean(),
        })
    yearly_summary = pd.DataFrame(yearly_rows)

    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    entry_rows = []
    for day in day_order:
        group = data.loc[data["day_name"] == day]
        entry_rows.append({
            "day_name": day,
            "requests": len(group),
            "median_calendar_days": group["calendar_days"].median(),
            "median_business_days": group["business_days"].median(),
        })
    entry_day_summary = pd.DataFrame(entry_rows)

    submission = activity / "submission"
    submission.mkdir(parents=True, exist_ok=True)
    channel_summary.to_csv(submission / "channel_summary.csv", index=False)
    yearly_summary.to_csv(submission / "yearly_summary.csv", index=False)
    entry_day_summary.to_csv(submission / "entry_day_summary.csv", index=False)
    return channel_summary, yearly_summary, entry_day_summary
