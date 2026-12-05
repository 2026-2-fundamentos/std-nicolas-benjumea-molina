from ._utils import read_table

def pregunta_13():
    left = read_table("tbl0.tsv")
    right = read_table("tbl2.tsv")
    return left.merge(right, on="c0").groupby("c1")["c5b"].sum().sort_index()
