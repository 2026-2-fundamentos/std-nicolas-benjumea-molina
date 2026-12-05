from collections import defaultdict

from ._utils import rows


def pregunta_03():
    totals = defaultdict(int)
    for row in rows():
        totals[row[0]] += int(row[1])
    return sorted(totals.items())
