"""M154: the parity (F1) of subwall.md for ALL layers, from the raw rows (a complete check over all monomials).

In the face dictionary of swarm/X78/review/cont/wall/own_engine.py the Frenet variables are
  odd  under (T, Z_j) -> (-T, -Z_j):  K0 = Kb0 = 1/T, u0 = ub0 = T, g0 = (x + b T^2)/T, gb0 = (x - b T^2)/T;
  even under it:                      Q_j, Qb_j  (Q_0 = (x - l/2)/2 + (Z/T + b T^2)/4, Q_{j+1} = (D + 2 i tau) Q_j,
                                      i tau = b T^2 - (Z/T + b T^2)/2, D T = -l T/2, D x = h - x^2 + b T Z).
So a raw monomial changes by the sign (-1)^(degree in the odd variables).  This script checks that the degree in the
odd variables has ONE parity over all monomials of each raw row, and that the raw rows combined in each polarized row
have the same parity.  Then every polarized row is invariant up to a sign under (T, Z_j) -> (-T, -Z_j), which is (F1)
at every T-layer.

Run: swarm/sw run M154 swarm/M154/lane/parity_raw.py > swarm/M154/lane/parity_raw.txt
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
from own_engine import load_raw, polarized, PROF

ODD = {"K0", "Kb0", "u0", "ub0", "g0", "gb0"}
CONST = set(PROF) | {"hF"}
raw = load_raw()
par = {}
for name, terms in sorted(raw.items()):
    ps = set()
    for c, mon in terms:
        d = 0
        for v, e in mon:
            if v in ODD:
                d += e
            else:
                assert v in CONST or (v[0] == "Q" and v.lstrip("Qb").isdigit()), (name, v)
        ps.add(d % 2)
    assert len(ps) == 1, (name, ps)
    par[name] = ps.pop()
    print(f"{name}: {len(terms)} monomials, degree in the odd variables is {'odd' if par[name] else 'even'} in all of them")
pol = polarized(raw)
for key, comb in pol.items():
    ps = {par[r] for r, w in comb}
    assert len(ps) == 1, (key, ps)
    print(f"polarized {key}: raw rows {[r for r, w in comb]} all of parity {ps.pop()}")
print("every raw row and every polarized row is invariant up to a sign under (T, Z_j) -> (-T, -Z_j)")
