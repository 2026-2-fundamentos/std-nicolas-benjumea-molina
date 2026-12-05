from ._utils import read_table

def pregunta_01():
    return int(len(read_table("tbl0.tsv")))
