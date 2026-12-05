from ._utils import read_table

def pregunta_06():
    return sorted(read_table("tbl1.tsv")["c4"].str.upper().unique().tolist())
