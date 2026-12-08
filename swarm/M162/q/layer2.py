"""M162: the second h-layer of the residual algebra at q, at g = 0, k and the other constants symbolic.
Rows h(A_i + B_i x); centred At_i = A_i + B_i s1/2.  At g = 0 the first layer is At_i(z,0) = c_i k z^5 (q/layer1).
X_i(m) = [z^m h^1] At_i.  The part of X_i invisible to the minors D_1j is the part proportional to c_i; the visible part
is Y_i(m) = c_1 X_i(m) - c_i X_1(m).  Printed: Y in the Taylor variables k, H3 = h_FGG, W2 = w_GG/w0, W3 = w_GGG/w0,
B3 = w_FGG/w0 and the remaining constants (substitution below), and the constants in the common
part X_1(m)/c_1.
Usage: swarm/sw run M162 swarm/M162/q/layer2.py [N] [C0 D0]
"""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
import indep_face as IF  # noqa: E402
from indep_rows import rows as export  # noqa: E402

GSYM = "gsym" in sys.argv[1:]
a = [int(x) for x in sys.argv[1:] if x != "gsym"]
N = a[0] if a else 8
C0, D0 = (a[1], a[2]) if len(a) >= 3 else (3, 5)
t0 = time.time()
R = export(None, log=lambda s: None)
rows = IF.line_rows_symbolic(R, C0, D0, False)
CT = IF.CTX
names = CT.names()
P = dict(zip(names, CT.gens()))
img = [CT.constant(0) if n == "g" and not GSYM else x for n, x in zip(names, CT.gens())]
rows = [{m: p.compose(*img) for m, p in r.items()} for r in rows]
rows = [{m: p for m, p in r.items() if p != 0} for r in rows]
wz, wh = 1, N + 1
s = IF.Solver(rows, wz, wh, N + 2 * wh)
vals, AB = s.solve((0, 3, 6))
(v0, v1), (e0, e1), (s0, s1) = vals
print(f"line (1,{C0},{D0}), g = {'symbolic' if GSYM else 0}; layers h^0, h^1 through z^{N} [{time.time()-t0:.0f}s]",
      flush=True)
# change of variables to H3 = h_FGG (stored in lFF), W3 = w_GGG/w0 (stored in mGGG)
# (all at g = 0)  H3 = h_FGG = l_FF + hF W2,  W2 = w_GG/w0 = l_GG + omG^2,  W3 = w_GGG/w0 = m_GGG + 3 omG l_GG + omG^3,
#                  B3 = w_FGG/w0 = b + k omG  (from w_FGG/w0 = m_FGG + omF l_GG + 2 l_FG omG + omF omG^2, omF = 4)
sub = []
for n, x in zip(names, CT.gens()):
    if n == "lFF":
        sub.append(x - P["hF"] * P["lGG"])
    elif n == "mGGG":
        sub.append(x - 3 * P["omG"] * P["lGG"] + 2 * P["omG"] ** 3)
    elif n == "lGG":
        sub.append(x - P["omG"] ** 2)
    elif n == "b":
        sub.append(x - P["k"] * P["omG"])
    else:
        sub.append(x)
REN = {"lFF": "H3", "mGGG": "W3", "lGG": "W2", "b": "B3"}
params = names[2:]


def coef(p, m, n):
    return CT.from_dict({(0, 0) + tuple(e[2:]): c for e, c in zip(p.monoms(), p.coeffs()) if e[0] == m and e[1] == n})


def show(p):
    occ = set()
    for e in p.monoms():
        occ.add("*".join((f"{REN.get(nm, nm)}^{e[2 + j]}" if e[2 + j] > 1 else REN.get(nm, nm))
                         for j, nm in enumerate(params) if e[2 + j]) or "1")
    return sorted(occ)


At = {i: s.cut(A + B * s1 * IF.fmpq(1, 2), N + wh) for i, (A, B) in AB.items()}
if GSYM:
    # g symbolic: only the union over rows of the constants in [z^m h^n] At_i, n = 0, 1 (Taylor variables)
    for n in (0, 1):
        for m in range(N + 1):
            occ = set()
            for i, p in At.items():
                X = coef(p, m, n).compose(*sub)
                if X:
                    occ |= set(show(X))
            print(f"z^{m} h^{n}: constants {sorted(occ)}", flush=True)
    print(f"[{time.time()-t0:.0f}s]")
    sys.exit()
cfs = {}
for i, p in At.items():
    c0 = coef(p, 5, 0)
    assert c0 == 0 or (c0 // P["k"]) * P["k"] == c0
    cfs[i] = (c0 // P["k"]).coeffs()[0] if c0 else IF.fmpq(0)
    assert all(e[1] > 0 or e[0] == 5 for e in p.monoms() if e[0] <= N and e[1] == 0), f"h^0 layer of At{i} not k z^5"
print("c_i:", {i: str(c) for i, c in cfs.items()}, flush=True)
base = min(i for i in cfs if cfs[i] != 0)
print(f"reference row {base}", flush=True)
ok = True
for m in range(N + 1):
    X = {i: coef(p, m, 1).compose(*sub) for i, p in At.items()}
    common = show(X[base])
    vis = set()
    for i in X:
        Y = cfs[base] * X[i] - cfs[i] * X[base]
        vis |= set(show(Y)) if Y else set()
    print(f"z^{m} h: common part (row {base}) constants {common}; visible (row-dependent) constants {sorted(vis)}",
          flush=True)
for m in (5, 6, 7):
    for i, p in At.items():
        X = coef(p, m, 1).compose(*sub)
        print(f"  [z^{m} h] At{i} = {X}".replace("lFF", "H3").replace("mGGG", "W3").replace("lGG", "W2").replace("b", "B3"), flush=True)
print(f"[{time.time()-t0:.0f}s]")
