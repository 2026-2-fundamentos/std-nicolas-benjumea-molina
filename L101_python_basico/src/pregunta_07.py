from collections import defaultdict

from ._utils import rows


def pregunta_07():
    groups = defaultdict(list)
    for row in rows():
        groups[int(row[1])].append(row[0])
    return sorted(groups.items())
