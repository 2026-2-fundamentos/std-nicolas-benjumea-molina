from ._utils import read_table

def pregunta_03():
    return read_table("tbl0.tsv")["c1"].value_counts().sort_index()
