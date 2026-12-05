"""X83 referee: the 13 varying-centre wall faces from the v5 engine (swarm/X78/review/v5/own_logjets.py: own Laurent
arithmetic and Frenet dictionary; shares only the raw-row loader with the lane's engine), compared with
swarm/X83/brief/vwall_faces.txt up to a nonzero rational factor.  Also writes the T^(e0+1) layers needed for the
B = 4 transverse check (own_normal.py) as sympy strings to review/own_layers_v5.txt.
Residue map: x0 -> X, h -> 1, l_k -> d^k L, Z_k -> d^k A with dX = 1 - X^2, dA = A (P - L/2), dL = u, dP = v."""
import sys, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "swarm/X78/review/v5"))
import own_v5_faces as V
import sympy as sp

t0 = time.time()
KEYS = ["C3", "L4_W11", "W30", "W31"] + [f"H3{v}" for v in range(4)] + [f"H4{v}" for v in range(5)]
Rg, G, names = V.jet_ring(["x0"], "lZ")
one = Rg.constant(1)
syms = {n: sp.Symbol(n) for n in names}
X, L, P, A, B = sp.symbols("X L P A B")
u, du, ddu, dddu, v, dv, ddv, dddv = sp.symbols("u du ddu dddu v dv ddv dddv")
chain = {X: 1 - X**2, L: u, u: du, du: ddu, ddu: dddu, P: v, v: dv, dv: ddv, ddv: dddv, A: A * (P - L / 2)}
def dres(f): return sp.expand(sum(sp.diff(f, k) * w for k, w in chain.items()))
Zj = [A]; Lj = [L, u, du, ddu, dddu]
for k in range(V.NJ): Zj.append(dres(Zj[-1]))
resid = {syms["x0"]: X, syms["h"]: 1}
for k in range(V.NJ):
    resid[syms[f"Z{k}"]] = Zj[k]
    if k < len(Lj): resid[syms[f"l{k}"]] = Lj[k]
lane = {k: sp.sympify(e) for k, e in (ln.split("|") for ln in (REPO / "swarm/X83/brief/vwall_faces.txt").read_text().splitlines())}
layers_out = []
ok = True
for key in KEYS:
    groups, mrow, mneg = V.row_info(V.RAW, V.POL[key])
    Lz = V.Lau(10 ** 6, Rg.constant(0))
    D = V.make_D(Lz, G, names, "lZ", (1, G["b"] * G["Z0"]))
    r = V.rows_on(Lz, {0: G["x0"]}, {0: G["l0"]}, {-1: G["Z0"]}, G, D, one, None, (key,))[key][1]
    e0 = min(r)
    face = V.to_sym(r[e0], names, syms)
    nxt = V.to_sym(r.get(e0 + 1, Rg.constant(0)), names, syms)
    layers_out.append(f"{key}|{e0}|{face}|{nxt}")
    used = {s for s in face.free_symbols if str(s)[0] in "lZ" and str(s)[1:].isdigit() and int(str(s)[1:]) >= len(Lj)}
    assert not used, (key, used)
    fr = sp.expand(face.subs(resid, simultaneous=True))
    pa = sp.Poly(fr, A)
    pars = {e[0] % 2 for e in pa.monoms()}
    assert len(pars) == 1, (key, pars)
    amin = min(e[0] for e in pa.monoms())
    g = sp.expand(sp.expand(fr / A**amin).subs(A, sp.sqrt(B)))
    ratio = sp.cancel(g / lane[key])
    same = ratio.is_Rational and ratio != 0
    ok &= bool(same)
    print(key, "first layer T^%d" % e0, "A-power", amin, "ratio to lane face:", ratio, flush=True)
(REPO / "swarm/X83/review/own_layers_v5.txt").write_text("\n".join(layers_out) + "\n")
print("ALL 13 FACES AGREE UP TO RATIONAL FACTORS" if ok else "MISMATCH")
print("time %.1f s" % (time.time() - t0))
