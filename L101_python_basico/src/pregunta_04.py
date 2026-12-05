from collections import Counter

from ._utils import rows


def pregunta_04():
    return sorted(Counter(row[2][5:7] for row in rows()).items())
