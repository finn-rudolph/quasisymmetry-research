"""M154: the thirteen wall faces with symbolic h_F (symbol h), slope residue dX = h - X^2.  Same engine and code as
swarm/M154/brief/faces_h.py (X78 continuation referee's own_engine.py, raw rows only); only h is symbolic.
Writes swarm/M154/lane/faces_hsym.txt.  At h = 0 the output must equal swarm/M154/brief/faces_h0.txt (checked).
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
import sympy as sp
from own_engine import load_raw, polarized, make_face, evaluate

hval = sp.Symbol('h')
raw = load_raw()
pol = polarized(raw)
ctx = make_face(N=4)
names = ctx["R"].names()
syms = {n: sp.Symbol(n) for n in names}
X, L, u, du, ddu, dddu, A, P, v, dv, ddv, dddv, B = sp.symbols("X L u du ddu dddu A P v dv ddv dddv B")
lj = [L, u, du, ddu, dddu]
chain = {X: hval - X**2, L: u, u: du, du: ddu, ddu: dddu, P: v, v: dv, dv: ddv, ddv: dddv, A: A * (P - L / 2)}
def dres(f):
    return sp.expand(sum(sp.diff(f, k) * w for k, w in chain.items()))
Zj = [A]
for k in range(5):
    Zj.append(dres(Zj[-1]))
resid = {syms["x"]: X, syms["h"]: hval}
for k in range(5):
    resid[syms[f"l{k}"]] = lj[k]
    resid[syms[f"Z{k}"]] = Zj[k]
def to_sym(p):
    out = 0
    for ex, c in p.to_dict().items():
        t = sp.Rational(int(c.p), int(c.q))
        for n, e in zip(names, ex):
            if e:
                t *= syms[n]**e
        out += t
    return out
keys = ["C3", "L4_W11", "W30", "W31"] + [f"H3{v}" for v in range(4)] + [f"H4{v}" for v in range(5)]
out = []
for key in keys:
    s = evaluate(ctx, raw, pol[key])
    k = next(i for i, c in enumerate(s.c) if c)
    fr = sp.expand(to_sym(s.c[k]).subs(resid, simultaneous=True))
    pa = sp.Poly(fr, A)
    pars = {e[0] % 2 for e in pa.monoms()}
    assert len(pars) == 1, (key, pars)
    amin = min(e[0] for e in pa.monoms())
    g = sp.expand(sp.expand(fr / A**amin).subs(A, sp.sqrt(B)))
    assert not g.has(sp.sqrt(B))
    print(key, "layer", k, "A-power", amin, flush=True)
    out.append(f"{key}|{g}")
Path("swarm/M154/lane/faces_hsym.txt").write_text("\n".join(out) + "\n")
h0 = {k: sp.sympify(e) for k, e in (ln.split('|') for ln in Path('swarm/M154/brief/faces_h0.txt').read_text().splitlines())}
for ln in out:
    k, e = ln.split('|')
    assert sp.expand(sp.sympify(e).subs(hval, 0) - h0[k]) == 0, k
print("h = 0 specialization equals swarm/M154/brief/faces_h0.txt for all", len(out), "faces")
