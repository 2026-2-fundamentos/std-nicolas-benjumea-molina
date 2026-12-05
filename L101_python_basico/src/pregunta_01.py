from ._utils import rows


def pregunta_01():
    return sum(int(row[1]) for row in rows())
