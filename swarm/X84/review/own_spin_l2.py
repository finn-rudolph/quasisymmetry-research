"""lambda = 2 in slope_projection.md: every term of the trace's (1,-5) layer (own normalization; the lane's (0,-5))
contains some s_j or some y_j with j >= 1."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import own_spin as osp
L = osp.layers(osp.SY["trace"])
bad = []
for e, c in L[(1, -5)]:
    has_s = any(e[osp.IS[f"s{j}"]] for j in range(osp.eng.JM))
    has_y = any(e[osp.IS[f"y{j}"]] for j in range(1, osp.eng.JM))
    if not (has_s or has_y):
        bad.append(e)
print("(1,-5) layer terms", len(L[(1, -5)]), "terms without s_j or y_j (j>=1):", bad)
