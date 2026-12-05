from pathlib import Path

import pandas as pd


def pregunta_01():
    activity = Path(__file__).resolve().parents[1]
    submission = activity / "submission"
    submission.mkdir(parents=True, exist_ok=True)
    outputs = {}
    for split in ["train", "test"]:
        records = []
        for target in ["negative", "neutral", "positive"]:
            folder = activity / "data" / split / target
            for file in sorted(folder.glob("*.txt")):
                phrase = file.read_text(encoding="utf-8").strip()
                records.append({"phrase": phrase, "target": target})
        frame = pd.DataFrame(records, columns=["phrase", "target"])
        frame.to_csv(submission / f"{split}_dataset.csv", index=False)
        outputs[split] = frame
    return outputs["train"], outputs["test"]
