"""Fork O: the lane's (n,z) determinant of W30, W31 on the ordinary finite-forcing chart (full and graded)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from affine_graph import Scalars, tables, graph, sym
for eng in ("review", "graded_review"):
    sc = Scalars({"kap": 0, "rho": 0})
    t = tables(eng, 1, sc, ("W30", "W31"))
    det, ser, out = graph(t, sc, 1, ("W30", "W31"))
    print(eng, "det", sym(det), "| n1", sym(ser[0][1]), "| z1", sym(ser[1][1]), flush=True)
print("complete")
