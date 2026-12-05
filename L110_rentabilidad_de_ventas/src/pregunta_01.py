from pathlib import Path

import pandas as pd


def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    activity = Path(__file__).resolve().parents[1]
    data = pd.read_csv(
        activity / "data" / "superstore_orders.csv.gz",
        compression="gzip",
        sep=";",
        decimal=",",
    )
    data.columns = data.columns.str.replace("\ufeff", "", regex=False)
    data["Discount"] = pd.to_numeric(data["Discount"], errors="coerce")
    data["Sales"] = pd.to_numeric(data["Sales"], errors="coerce")
    data["Profit"] = pd.to_numeric(data["Profit"], errors="coerce")

    def summarize(frame):
        loss = frame.loc[frame["Profit"] < 0, "Profit"]
        sales = frame["Sales"].sum()
        profit = frame["Profit"].sum()
        return {
            "lines": len(frame),
            "sales": sales,
            "profit": profit,
            "profit_margin": profit / sales if sales else 0.0,
            "loss_lines": int((frame["Profit"] < 0).sum()),
            "loss_line_rate": float((frame["Profit"] < 0).mean()) if len(frame) else 0.0,
            "lost_profit": -loss.sum(),
        }

    totals = summarize(data)
    summary = pd.DataFrame([{
        "lines": totals["lines"],
        "orders": data["Order ID"].nunique(),
        "sales": totals["sales"],
        "profit": totals["profit"],
        "profit_margin": totals["profit_margin"],
        "loss_lines": totals["loss_lines"],
        "loss_line_rate": totals["loss_line_rate"],
        "lost_profit": totals["lost_profit"],
    }])

    bands = pd.cut(
        data["Discount"],
        bins=[-0.000001, 0, 0.05, 0.10, float("inf")],
        labels=["0%", "1%-5%", "6%-10%", "más de 10%"],
        include_lowest=True,
    )
    band_rows = []
    for band in ["0%", "1%-5%", "6%-10%", "más de 10%"]:
        frame = data.loc[bands == band]
        values = summarize(frame)
        band_rows.append({
            "discount_band": band,
            "lines": values["lines"],
            "sales": values["sales"],
            "profit": values["profit"],
            "profit_margin": values["profit_margin"],
            "loss_line_rate": values["loss_line_rate"],
            "lost_profit": values["lost_profit"],
        })
    discounts = pd.DataFrame(band_rows)

    grouped = data.groupby(["Customer Segment", "Product Category"], sort=False)
    segment_rows = []
    for (segment, category), frame in grouped:
        values = summarize(frame)
        if values["lines"] >= 100:
            segment_rows.append({
                "Customer Segment": segment,
                "Product Category": category,
                "lines": values["lines"],
                "sales": values["sales"],
                "profit": values["profit"],
                "profit_margin": values["profit_margin"],
                "lost_profit": values["lost_profit"],
            })
    segments = pd.DataFrame(segment_rows).sort_values(
        "lost_profit", ascending=False, kind="stable"
    ).head(5).reset_index(drop=True)

    submission = activity / "submission"
    submission.mkdir(parents=True, exist_ok=True)
    summary.to_csv(submission / "profitability_summary.csv", index=False)
    discounts.to_csv(submission / "discount_summary.csv", index=False)
    segments.to_csv(submission / "priority_segments.csv", index=False)
    return summary, discounts, segments
