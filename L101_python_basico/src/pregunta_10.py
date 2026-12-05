from ._utils import metrics, rows


def pregunta_10():
    return [(row[0], len(row[3].split(",")), len(metrics(row[4]))) for row in rows()]
