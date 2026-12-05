"""Brief writer's first test for X83: the square-root wall with VARYING centre at h_F != 0 (h_F = 1).

Faces of the 13 polarized rows at the wall (Z = T z a unit, x, l bounded), from the X78 continuation referee's
own engine (swarm/X78/review/cont/wall/own_engine.py; raw rows only), as in own_face.py but with the centre
residue X kept free: dX = 1 - X^2 (h_F = 1), dB = B(2P - L), dA = A(P - L/2), dL = u, dP = v.
Writes the faces (after A -> sqrt(B)) to vwall_faces.txt as sympy strings, for vwall_invariant.py.
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
import sympy as sp
from own_engine import load_raw, polarized, make_face, evaluate, PROF

t0 = time.time()
raw = load_raw()
pol = polarized(raw)
ctx = make_face(N=4)
names = ctx["R"].names()
syms = {n: sp.Symbol(n) for n in names}
X, L, u, du, ddu, dddu, A, P, v, dv, ddv, dddv, B = sp.symbols("X L u du ddu dddu A P v dv ddv dddv B")
lj = [L, u, du, ddu, dddu]
chain = {X: 1 - X**2, L: u, u: du, du: ddu, ddu: dddu, P: v, v: dv, dv: ddv, ddv: dddv, A: A * (P - L / 2)}


def dres(f):
    return sp.expand(sum(sp.diff(f, k) * w for k, w in chain.items()))


Zj = [A]
for k in range(5):
    Zj.append(dres(Zj[-1]))
resid = {syms["x"]: X, syms["h"]: 1}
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
Path("swarm/X83/brief/vwall_faces.txt").write_text("\n".join(out) + "\n")
print("time %.1f s" % (time.time() - t0))
print("EXIT 0")
