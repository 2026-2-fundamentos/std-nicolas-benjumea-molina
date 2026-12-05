from collections import Counter

from ._utils import rows


def pregunta_02():
    return sorted(Counter(row[0] for row in rows()).items())
