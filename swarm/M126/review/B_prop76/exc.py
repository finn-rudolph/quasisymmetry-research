"""Exceptional set of the degree-4 system and the degree-5 rank there (uses deg5_rows.pkl from deg5.py)."""
import os
import pickle
import time
import sympy as sp
from sympy import I

t0 = time.time()
here = os.path.dirname(os.path.abspath(__file__))
D = pickle.load(open(os.path.join(here, 'deg5_rows.pkl'), 'rb'))
m, al, be, ga, de = sp.symbols('m alpha beta gamma delta')
e5, ep5 = sp.symbols('eps5 epsp5')
# srepr -> expression
from sympy import Symbol, Integer, Rational, Add, Mul, Pow  # noqa: F401  (for eval of srepr)
rows = [(lab, eval(a), eval(b)) for lab, a, b in D['rows']]
n = sp.Symbol('n', real=True, nonzero=True)
aR, bR, gR, dR = sp.symbols('alpha beta gamma delta', real=True)
toreal = {al: aR, be: bR, ga: gR, de: dR, m: I * n}

# ---- 1. the 3x2 degree-4 system, minors, exceptional set (in real variables) ----
M4 = sp.Matrix([[a, b] for _, a, b in rows[:3]])
m12 = sp.expand((M4[0, 0] * M4[1, 1] - M4[0, 1] * M4[1, 0]).subs(toreal))
m13 = sp.expand((M4[0, 0] * M4[2, 1] - M4[0, 1] * M4[2, 0]).subs(toreal))
pref = sp.expand((n**2 - 1)**2)
Xn = sp.expand(sp.cancel(m12 / pref))
Yn = sp.expand(sp.cancel(m13 / pref))
Xr, Xi = [sp.expand(t) for t in Xn.as_real_imag()]
Yr, Yi = [sp.expand(t) for t in Yn.as_real_imag()]
print('Re X =', Xr, '\nIm X =', Xi, '\nRe Y =', Yr, '\nIm Y =', Yi)
gs = sp.solve(Xi, gR)
ds = sp.solve(Yi, dR)
assert len(gs) == 1 and len(ds) == 1
rho = aR**2 + bR**2
print('Im X = 0 <=> gamma =', sp.factor(gs[0]), '; check lane:', sp.simplify(gs[0] + aR * (18 * rho / n**2 + (2 * n**2 + 1) / sp.Integer(2))))
print('Im Y = 0 <=> delta =', sp.factor(ds[0]), '; check lane:', sp.simplify(ds[0] + bR * (54 * rho / n**2 + (2 * n**2 + 5) / sp.Integer(4))))
Xs = sp.expand(Xr.subs({gR: gs[0], dR: ds[0]}))
Ys = sp.expand(Yr.subs({gR: gs[0], dR: ds[0]}))
Pp = 2 * n**4 + 20736 * rho**2 / n**2 + 144 * rho * (2 * n**2 + 1)
print('Y on Im=0:', sp.factor(Ys), '; lane identity Y = ab[576n^2-1008-41472 rho/n^2]:',
      sp.simplify(Ys - aR * bR * (576 * n**2 - 1008 - 41472 * rho / n**2)))
print('lane identity alpha X = alpha P - beta Y:', sp.simplify(aR * Xs - (aR * Pp - bR * Ys)))
# (so with X = Y = 0 and alpha != 0: P = 0, impossible as P > 0.)  alpha = 0:
q = sp.expand(Xs.subs(aR, 0))
t = sp.Symbol('t')
qn = 62208 * t**2 / n**2 - 288 * (n**2 - 4) * t + 2 * n**4
print('alpha = 0: gamma =', gs[0].subs(aR, 0), ', X =', sp.factor(q), '; equals q_n(beta^2):', sp.simplify(q - qn.subs(t, bR**2)))
print('Y at alpha = 0 after Im = 0:', sp.simplify(Ys.subs(aR, 0)))
disc = sp.factor(sp.discriminant(sp.numer(sp.together(qn)), t))
print('disc_t numer(q_n) =', disc)
for nv in range(1, 9):
    rts = sp.Poly(sp.numer(sp.together(qn.subs(n, nv))), t).nroots()
    print('  n =', nv, ' roots of q_n:', rts)
# kernel on the exceptional set: delta(beta) in the m variable
nsq = -m**2
dexc = -be * (54 * be**2 / nsq + (2 * nsq + 5) / sp.Integer(4))
qm = sp.expand(62208 * t**2 / nsq - 288 * (nsq - 4) * t + 2 * nsq**2)       # q_n in terms of m
exc = {al: 0, ga: 0, de: dexc}
v = (12 * I * be, -(-I * m)**3)                                         # (12 i beta, -n^3), n = -i m
assert sp.expand(v[1] - (-I * m**3)) == 0


def reduce_mod_q(expr):
    """expr polynomial in beta (Laurent in m); reduce beta^2 = t mod q(t); returns (even part, odd part / beta)"""
    expr = sp.expand(expr)
    P = sp.Poly(expr, be)
    ev, od = 0, 0
    for (k,), c in P.terms():
        if k % 2 == 0:
            ev += c * t**(k // 2)
        else:
            od += c * t**((k - 1) // 2)
    dom = sp.QQ_I.frac_field(m)
    qp = sp.Poly(qm, t, domain=dom)

    def red(p):
        return sp.factor(sp.Poly(sp.expand(p), t, domain=dom).rem(qp).as_expr())
    return red(ev), red(od)


vals = []
for lab, a, b in rows:
    val = sp.expand((a * v[0] + b * v[1]).subs(exc))
    vals.append((lab, val))
for lab, val in vals[:3]:
    ev, od = reduce_mod_q(val)
    print('degree-4 row', lab, 'on kernel vector mod q:', ev, od)

# ---- 2. degree 5 on the exceptional set ----
V = [val for _, val in vals[3:]]
A_ = [sp.expand(Vj.subs({e5: 0, ep5: 0})) for Vj in V]
B_ = [sp.expand(Vj.coeff(e5)) for Vj in V]
C_ = [sp.expand(Vj.coeff(ep5)) for Vj in V]
for j in range(3):
    assert sp.expand(V[j] - A_[j] - B_[j] * e5 - C_[j] * ep5) == 0
print('eps5 coefficients of rows 4-6 on the kernel vector:', [sp.factor(c) for c in B_])
print('epsp5 coefficients:', [sp.factor(c) for c in C_])
# eps-free combinations: left kernel of [B C]
BC = sp.Matrix([[B_[j], C_[j]] for j in range(3)])
lk = BC.T.nullspace()
print('left kernel of [B C] (eps-free combinations of rows 4..6):', [[sp.factor(c) for c in w] for w in lk])
# lane: "sum of the fourth and sixth"
s46 = sp.expand(V[0] + V[2])
print('my row4 + row6 contains eps5/epsp5:', s46.has(e5), s46.has(ep5))
Det = sp.expand(sp.Matrix([[A_[j], B_[j], C_[j]] for j in range(3)]).det())
print('det[a b c] =', sp.factor(Det))
for w in lk:
    comb = sp.factor(sp.expand(sum(w[j] * V[j] for j in range(3))))
    print('eps-free combination value:', comb, '  eps-free:', not comb.has(e5) and not comb.has(ep5))
pickle.dump({'Det': sp.srepr(Det), 'combs': [sp.srepr(sp.expand(sum(w[j] * V[j] for j in range(3)))) for w in lk],
             'V': [sp.srepr(Vj) for Vj in V]}, open(os.path.join(here, 'exc_vals.pkl'), 'wb'))
print(f'time {time.time() - t0:.1f}s')
