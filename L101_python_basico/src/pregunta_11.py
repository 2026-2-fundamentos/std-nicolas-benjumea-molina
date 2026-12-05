from collections import defaultdict

from ._utils import rows


def pregunta_11():
    totals = defaultdict(int)
    for row in rows():
        for code in row[3].split(","):
            totals[code] += int(row[1])
    return dict(sorted(totals.items()))
