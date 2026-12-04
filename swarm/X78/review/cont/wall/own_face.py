"""Own recomputation of the stationary square-root wall residue face (X78 stationary_wall.md, first part).

Face of C3, W11, W30, W31 at the wall (Z = T z a unit), from the raw rows with the referee's Frenet dictionary,
with D-jets of Z (the lane uses normalized jets D^j z / z).  Then: determinant in (u, v) = (dL, dP),
factorization of the N row, C3, the Q(B) test of tangency, the stationary equilibria and B = 1, 4.
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
from own_engine import load_raw, polarized, make_face, evaluate, PROF

t0 = time.time()
raw = load_raw()
pol = polarized(raw)
ctx = make_face(N=4)
names = ctx["R"].names()
syms = {n: sp.Symbol(n) for n in names}
L, u, du, ddu, A, P, v, dv, ddv, B = sp.symbols("L u du ddu A P v dv ddv B")
lj = [L, u, du, ddu, sp.Symbol('dddu')]


def dres(f):
    """residue derivation on (A, P, L) jets; dA = A (P - L/2)."""
    chain = {L: u, u: du, du: ddu, ddu: sp.Symbol('dddu'), P: v, v: dv, dv: ddv, ddv: sp.Symbol('dddv'),
             A: A * (P - L / 2)}
    return sp.expand(sum(sp.diff(f, k) * w for k, w in chain.items()))


Zj = [A]
for k in range(5):
    Zj.append(dres(Zj[-1]))
resid = {syms["x"]: 1, syms["h"]: 1}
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


faces = {}
for key in ("C3", "L4_W11", "W30", "W31"):
    s = evaluate(ctx, raw, pol[key])
    k = next(i for i, c in enumerate(s.c) if c)
    f = to_sym(s.c[k])
    fr = sp.expand(f.subs(resid, simultaneous=True))
    # parity in A: write as A^a * poly(B)
    pa = sp.Poly(fr, A)
    pars = {e[0] % 2 for e in pa.monoms()}
    assert len(pars) == 1, (key, pars)
    amin = min(e[0] for e in pa.monoms())
    g = sp.expand(fr / A**amin)
    g = sp.expand(g.subs(A, sp.sqrt(B)))
    assert not g.has(sp.sqrt(B))
    faces[key] = g
    free = sorted(map(str, g.free_symbols))
    print(key, "face at relative layer", k, "(nominal exponent", s.m, ") A-power", amin, "free", free, flush=True)

C, W, M, N = (faces[k] for k in ("C3", "L4_W11", "W30", "W31"))
for nm, f in (("W", W), ("M", M)):
    assert sp.Poly(f, u, v, du, dv, ddv, ddu).total_degree() <= 1 and not f.has(du, dv, ddv, ddu), nm
    print(nm, "is affine in (u,v) and free of second derivatives", flush=True)
J = sp.Matrix([[sp.diff(W, u), sp.diff(W, v)], [sp.diff(M, u), sp.diff(M, v)]])
det = sp.factor(J.det())
print("determinant in (u,v):", det, flush=True)
sol = sp.solve([W, M], [u, v], dict=True)[0]
fu, fv = sp.factor(sol[u]), sp.factor(sol[v])
print("C3 free symbols", sorted(map(str, C.free_symbols)), flush=True)
dB = B * (2 * P - L)


def Dr(f):
    """residue derivation on rational functions of (B, L, P) using the solved u, v."""
    return sp.diff(f, B) * dB + sp.diff(f, L) * fu + sp.diff(f, P) * fv


Nsub = N.subs({du: Dr(fu), dv: Dr(fv)}, simultaneous=True).subs({u: fu, v: fv}, simultaneous=True)
Nn = sp.factor(Nsub)
num = sp.fraction(sp.together(Nsub))[0]
fl = sp.factor_list(num)
LP = [(f, e) for f, e in fl[1] if f.has(L) or f.has(P)]
print("N numerator factors with L,P:", [(sp.Poly(f, L, P).total_degree(), e) for f, e in LP], flush=True)
print("N other factors:", [(f, e) for f, e in fl[1] if not (f.has(L) or f.has(P))], fl[0], flush=True)
lin = [f for f, e in LP if sp.Poly(f, L, P).total_degree() == 1][0]
quad = [f for f, e in LP if sp.Poly(f, L, P).total_degree() == 2][0]
print("linear factor", lin, flush=True)
Cs = sp.together(C.subs({u: fu, v: fv}, simultaneous=True))
C1 = sp.fraction(sp.together(Dr(Cs)))[0]
C1 = sp.factor_list(C1)
C1 = sp.prod([f**e for f, e in C1[1] if f.has(L) or f.has(P)])
print("D(C) numerator free symbols", sorted(map(str, C1.free_symbols)), flush=True)
# Q(B) test: ideal (A, C1, D A, D C1) in Q(B)[L,P]
for nm, Af in (("linear", lin), ("quadratic", quad)):
    gens = [Af, C1, sp.fraction(sp.together(Dr(Af)))[0], sp.fraction(sp.together(Dr(C1)))[0]]
    gb = sp.groebner([sp.expand(g) for g in gens], L, P, domain=sp.QQ.frac_field(B), order='grevlex')
    print("Q(B)-ideal for", nm, "factor:", list(gb.exprs), flush=True)
# stationary: P = L/2, then 2 v = u
comp = sp.factor((2 * fv - fu).subs(P, L / 2))
print("stationary compatibility 2v-u at P=L/2:", comp, flush=True)
fix = {P: L / 2, u: 0, v: 0, du: 0, dv: 0, ddv: 0, ddu: 0}
three = [sp.factor(f.subs(fix, simultaneous=True)) for f in (W, M, N)]
print("W,M,N at constant L, P=L/2:", three, flush=True)
g = sp.Symbol('g')
gb = sp.groebner([sp.numer(sp.together(f)) for f in three] + [g * B * (B - 1) * (B - 4) * (L - 2) - 1], g, L, B, order='lex')
print("saturated by B(B-1)(B-4)(L-2):", list(gb.exprs), flush=True)
print("C3 at L=2,P=1, u=v=0:", sp.factor(C.subs({**fix, L: 2}, simultaneous=True)), flush=True)
# exceptional amplitudes: B = 1, 4 with P = L/2, v = u/2, dv = du/2 (D_0 B = 0)
for b0 in (1, 4):
    fx = {B: b0, P: L / 2, v: u / 2, dv: du / 2, ddv: ddu / 2}
    rows = {k: sp.factor(faces[k].subs(fx, simultaneous=True)) for k in faces}
    print("B =", b0, rows, flush=True)
print("time %.1f s" % (time.time() - t0))
print("EXIT 0")
