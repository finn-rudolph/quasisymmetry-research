"""M328. Verify the reflection parity: under rho (b11,c21,e31,e13 and the imaginary parts of all jets -> minus),
each coefficient part F is mapped to +F or -F.  Prints the parity table.
usage: parity.py weil_pickle"""
import sys
sys.path.insert(0, "swarm/M328/review/code")
from weil import load
R, E = load(sys.argv[1])
names = list(R.names()); G = dict(zip(names, R.gens()))
if names[0] == "T":
    ODD = {"b11", "c21", "e31", "e13"} | {v for v in names if v[0] in "XUV" and v.endswith("i")}
else:   # T = j tau: a jet of T-weight w is j^w times a real number on the fixed locus
    def w(v):
        return int(v[1:-1]) + (1 if v[0] == "V" else 0)
    ODD = {"b11", "c21", "e31", "e13"} | {v for v in names if v[0] in "XUV" and v[-1] == ("r" if w(v) % 2 else "i")}
sub = [-G[v] if v in ODD else G[v] for v in names]
tab = {}
bad = []
for l, f in E.items():
    g = f.compose(*sub)
    if g == f:
        tab[l] = "+"
    elif g == -f:
        tab[l] = "-"
    else:
        bad.append(l)
rows = sorted({l[0] for l in E}, key="RQCMN".index)
N = max(int(l[1:-1]) for l in E)
for s in rows:
    print(s, " ".join(f"{m}:{''.join(tab.get(f'{s}{m}{p}', '.') + p for p in 'ri')}" for m in range(N + 1)))
print("parts without definite parity:", bad)
