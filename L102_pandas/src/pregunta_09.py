from ._utils import read_table

def pregunta_09():
    frame = read_table("tbl0.tsv")
    frame["year"] = frame["c3"].str[:4]
    return frame
