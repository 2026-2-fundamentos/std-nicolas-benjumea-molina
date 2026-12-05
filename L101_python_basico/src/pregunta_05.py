from collections import defaultdict

from ._utils import rows


def pregunta_05():
    values = defaultdict(list)
    for row in rows():
        values[row[0]].append(int(row[1]))
    return [(key, max(items), min(items)) for key, items in sorted(values.items())]
