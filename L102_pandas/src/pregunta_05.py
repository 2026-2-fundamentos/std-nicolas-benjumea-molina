from ._utils import read_table

def pregunta_05():
    return read_table("tbl0.tsv").groupby("c1")["c2"].max().sort_index()
