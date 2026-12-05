import json
from pathlib import Path

import pandas as pd


def pregunta_01():
    activity = Path(__file__).resolve().parents[1]
    data = pd.read_csv(activity / "data" / "insurance.csv.gz", compression="gzip")
    original_qis = ["age", "sex", "bmi", "children", "region"]
    original_sizes = data.groupby(original_qis, dropna=False).size()

    data = data.copy()
    data["age_group"] = pd.cut(data["age"], bins=[18, 30, 40, 50, 65], right=False,
        labels=["18-29", "30-39", "40-49", "50-64"]).astype(str)
    data["bmi_group"] = pd.cut(data["bmi"], bins=[float("-inf"), 18.5, 25, 30, float("inf")], right=False,
        labels=["bajo peso", "normal", "sobrepeso", "obesidad"]).astype(str)
    data["children_group"] = data["children"].map(lambda value: "0" if value == 0 else ("1-2" if value <= 2 else "3+"))

    schemas = {
        "with_children": ["age_group", "sex", "bmi_group", "children_group", "region"],
        "without_children": ["age_group", "sex", "bmi_group", "region"],
    }
    scheme_stats = {}
    published_rows = {}
    for name, qis in schemas.items():
        sizes = data.groupby(qis, dropna=False).size()
        publish_mask = data.groupby(qis, dropna=False)["age"].transform("size") >= 5
        published = data.loc[publish_mask].copy()
        published_rows[name] = published
        published_groups = published.groupby(qis, dropna=False)
        diversity = published_groups["smoker"].nunique()
        counts = published_groups.size()
        scheme_stats[name] = {
            "quasi_identifiers": qis,
            "equivalence_classes": int(len(sizes)),
            "k_before_suppression": int(sizes.min()),
            "suppressed_records": int((sizes[sizes < 5]).sum()),
            "published_records": int(publish_mask.sum()),
            "published_classes": int((sizes >= 5).sum()),
            "classes_without_smoker_diversity": int((diversity == 1).sum()),
            "records_without_smoker_diversity": int(counts[diversity == 1].sum()),
        }
    selected = min(scheme_stats, key=lambda name: scheme_stats[name]["suppressed_records"])
    published = published_rows[selected]
    published_columns = schemas[selected] + ["smoker", "charges"]
    published = published[published_columns]
    report = {
        "original_k": int(original_sizes.min()),
        "original_unique_records": int((original_sizes == 1).sum()),
        "schemes": scheme_stats,
        "selected_scheme": selected,
        "mean_charges_original": float(data["charges"].mean()),
        "mean_charges_published": float(published["charges"].mean()),
        "smoker_rate_original": float(data["smoker"].eq("yes").mean()),
        "smoker_rate_published": float(published["smoker"].eq("yes").mean()),
    }
    submission = activity / "submission"
    submission.mkdir(parents=True, exist_ok=True)
    (submission / "privacy_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    published.to_csv(submission / "insurance_published.csv", index=False)
    return report
