from collections import defaultdict

from ._utils import metrics, rows


def pregunta_12():
    totals = defaultdict(int)
    for row in rows():
        totals[row[0]] += sum(value for _, value in metrics(row[4]))
    return dict(sorted(totals.items()))
