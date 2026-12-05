from collections import Counter

from ._utils import metrics, rows


def pregunta_09():
    counts = Counter(key for row in rows() for key, _ in metrics(row[4]))
    return dict(sorted(counts.items()))
