from ._utils import read_table

def pregunta_04():
    return read_table("tbl0.tsv").groupby("c1")["c2"].mean().sort_index()
