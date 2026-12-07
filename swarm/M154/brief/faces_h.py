"""M154 brief writer's first test, step 1: X83's thirteen wall faces (square-root wall, w = 1, varying centre X)
regenerated at a given h_F (argument), with the slope residue dX = h_F - X^2.  Same engine as X83's
brief/vwall_faces.py (the X78 continuation referee's own engine, raw rows only); the only change is h_F.
Writes swarm/M154/brief/faces_h<h>.txt.  At h = 1 the output must equal swarm/X83/brief/vwall_faces.txt.
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
import sympy as sp
from own_engine import load_raw, polarized, make_face, evaluate

hval = sp.Integer(int(sys.argv[1]))
t0 = time.time()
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
    f = to_sym(s.c[k])
    fr = sp.expand(f.subs(resid, simultaneous=True))
    if fr == 0:
        print(key, "face vanishes identically at the wall residue", flush=True)
        continue
    pa = sp.Poly(fr, A)
    pars = {e[0] % 2 for e in pa.monoms()}
    assert len(pars) == 1, (key, pars)
    amin = min(e[0] for e in pa.monoms())
    g = sp.expand(fr / A**amin)
    g = sp.expand(g.subs(A, sp.sqrt(B)))
    assert not g.has(sp.sqrt(B))
    free = sorted(map(str, g.free_symbols))
    print(key, "layer", k, "nominal", s.m, "A-power", amin, "free", free, flush=True)
    out.append(f"{key}|{g}")
Path(f"swarm/M154/brief/faces_h{int(hval)}.txt").write_text("\n".join(out) + "\n")
print("time %.1f s" % (time.time() - t0))
