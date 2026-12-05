from collections import defaultdict

from ._utils import rows


def pregunta_08():
    groups = defaultdict(set)
    for row in rows():
        groups[int(row[1])].add(row[0])
    return [(value, sorted(letters)) for value, letters in sorted(groups.items())]
