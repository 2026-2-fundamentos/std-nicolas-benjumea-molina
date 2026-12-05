from ._utils import read_table

def pregunta_12():
    frame = read_table("tbl2.tsv")
    frame["pair"] = frame["c5a"].astype(str) + ":" + frame["c5b"].astype(str)
    result = frame.groupby("c0")["pair"].apply(lambda values: ",".join(sorted(values)))
    return result.rename("c5").reset_index()
