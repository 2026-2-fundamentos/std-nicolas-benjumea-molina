from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def build_cohort_analysis() -> pd.DataFrame:
    activity = Path(__file__).resolve().parents[1]
    data = pd.read_csv(activity / "data" / "sales.csv.gz", compression="gzip")
    data["OrderDate"] = pd.to_datetime(data["OrderDate"])
    data = data.dropna(subset=["CustomerID", "OrderDate"]).copy()
    data["cohort_period"] = data["OrderDate"].dt.to_period("M")
    first = data.groupby("CustomerID")["cohort_period"].min().rename("cohort_period")
    data = data.join(first, on="CustomerID", rsuffix="_first")
    data["period_index"] = (
        (data["cohort_period"].dt.year - data["cohort_period_first"].dt.year) * 12
        + data["cohort_period"].dt.month - data["cohort_period_first"].dt.month
    )
    active = data.groupby(["cohort_period_first", "period_index"])["CustomerID"].nunique().rename("active_customers")
    result = active.reset_index().rename(columns={"cohort_period_first": "cohort_month"})
    result["cohort_month"] = result["cohort_month"].astype(str)
    sizes = result.loc[result["period_index"] == 0].set_index("cohort_month")["active_customers"]
    result["cohort_size"] = result["cohort_month"].map(sizes).astype(int)
    result["retention_rate"] = result["active_customers"] / result["cohort_size"]
    result = result[["cohort_month", "period_index", "active_customers", "cohort_size", "retention_rate"]]
    result = result.sort_values(["cohort_month", "period_index"]).reset_index(drop=True)

    submission = activity / "submission"
    submission.mkdir(parents=True, exist_ok=True)
    result.to_csv(submission / "cohort_retention.csv", index=False)
    pivot = result.pivot(index="cohort_month", columns="period_index", values="retention_rate")
    matrix = np.ma.masked_invalid(pivot.to_numpy(dtype=float))
    fig, ax = plt.subplots(figsize=(10, max(4, 0.55 * len(pivot))))
    cmap = plt.get_cmap("YlGnBu").with_extremes(bad="white")
    image = ax.imshow(matrix, aspect="auto", cmap=cmap, vmin=0, vmax=1)
    ax.set_yticks(range(len(pivot.index)), pivot.index)
    ax.set_xticks(range(len(pivot.columns)), pivot.columns)
    ax.set_xlabel("Período desde la primera compra (meses)")
    ax.set_ylabel("Cohorte de primera compra")
    ax.set_title("Retención mensual por cohorte")
    for row in range(matrix.shape[0]):
        for col in range(matrix.shape[1]):
            if not np.ma.is_masked(matrix[row, col]):
                ax.text(col, row, f"{matrix[row, col]:.0%}", ha="center", va="center", fontsize=7)
    fig.colorbar(image, ax=ax, label="Retención")
    fig.tight_layout()
    fig.savefig(submission / "cohort_retention_heatmap.png", dpi=150)
    plt.close(fig)
    return result
