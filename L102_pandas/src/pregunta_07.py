from ._utils import read_table

def pregunta_07():
    return read_table("tbl0.tsv").groupby("c1")["c2"].sum().sort_index()
