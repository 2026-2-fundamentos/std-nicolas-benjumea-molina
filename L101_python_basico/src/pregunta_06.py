from collections import defaultdict

from ._utils import metrics, rows


def pregunta_06():
    values = defaultdict(list)
    for row in rows():
        for key, value in metrics(row[4]):
            values[key].append(value)
    return [(key, min(items), max(items)) for key, items in sorted(values.items())]
