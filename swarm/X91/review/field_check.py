"""Check that field.txt's D_t..D_v equal the closed forms of N_proof_nodes.md section 4."""
import sys
from pathlib import Path
ROWS = Path(__file__).resolve().parents[3] / "swarm/M146/attach/rows"
sys.path.insert(0, str(ROWS))
import laurent as L
F = L._read(ROWS / "field.txt", L.ALL)
v = L.var
def lin(*terms):
    out = {}
    for s, f in terms:
        out = L.add(out, f, s)
    return out
t, c, d, a, u, vv, e, dl, hF = (v(n) for n in ("t", "c", "d", "a", "u", "v", "e", "dl", "hF"))
two = lambda f: L.add(f, f)
sigma = lin((1, L.mul(dl, t)), (2, c), (-2, d))
closed = {
    "D_t": L.mul(t, lin((2, c), (2, d), (-2, a), (-1, L.mul(dl, t)))),
    "D_c": L.mul(c, lin((1, u), (1, sigma))),
    "D_d": L.mul(d, lin((1, vv), (-1, sigma))),
    "D_a": lin((1, hF), (-1, L.mul(a, a)), (-2, L.mul(dl, L.mul(t, c)))),
    "D_u": lin((1, F["A"]), (1, e), (-1, L.mul(u, u))),
    "D_v": lin((1, F["A"]), (-1, e), (-1, L.mul(vv, vv))),
}
for k, g in closed.items():
    diff = {m: x for m, x in L.add(F[k], g, -1).items() if x != 0}
    print(k, len(F[k]), "EQUAL" if not diff else f"DIFFER {len(diff)}")
print("A terms", len(F["A"]), "D_e terms", len(F["D_e"]))
