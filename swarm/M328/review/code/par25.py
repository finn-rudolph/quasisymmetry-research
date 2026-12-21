"""M328. Debug the reflection parity in 25: for an assignment of odd amplitude parts, list equations without
definite parity (smallest first) and the monomials that break it.
usage: par25.py weil25_pickle odd_amp_parts(comma)"""
import sys
sys.path.insert(0, "swarm/M328/review/code")
from weil import load
R, E = load(sys.argv[1])
names = list(R.names()); G = dict(zip(names, R.gens()))
odd = {"b11", "c21", "e31", "e13"} | {v for v in names if v[0] in "XUV" and v[1:-1].isdigit() and v.endswith("i")}
odd |= set(sys.argv[2].split(","))
sub = [-G[v] if v in odd else G[v] for v in names]
bad = []
for l in sorted(E, key=lambda l: len(E[l])):
    f = E[l]; g = f.compose(*sub)
    if g != f and g != -f:
        bad.append(l)
        if len(bad) <= 3:
            ev = (f + g); od = (f - g)
            print(l, len(f), "even part", len(ev), "odd part", len(od))
            small = ev if len(ev) <= len(od) else od
            print("   smaller part:", str(small)[:500])
print("bad:", bad[:40], len(bad))
