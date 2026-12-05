from ._utils import read_table

def pregunta_02():
    return int(read_table("tbl0.tsv").shape[1])
