from ._utils import read_table

def pregunta_10():
    grouped = read_table("tbl0.tsv").groupby("c1")["c2"].apply(lambda values: ":".join(map(str, sorted(values))))
    return grouped.to_frame(name="c2").sort_index()
