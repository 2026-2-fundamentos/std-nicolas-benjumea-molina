from ._utils import read_table

def pregunta_08():
    frame = read_table("tbl0.tsv")
    frame["suma"] = frame["c0"] + frame["c2"]
    return frame
