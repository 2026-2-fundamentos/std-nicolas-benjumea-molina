from ._utils import read_table

def pregunta_11():
    frame = read_table("tbl1.tsv")
    result = frame.groupby("c0")["c4"].apply(lambda values: ",".join(sorted(set(values))))
    return result.rename("c4").reset_index()
