"""
Check of the X59 statement against M126's code (independent route: sympy calculus on an explicit curve, mpmath 50 digits).

The statement: for a closed curve with curvature kappa > 0, torsion tau (arclength s), put p = kappa'/kappa + i tau,
u = kappa^-2, m' = 2 u tau, and
    I    = u (|p|^2)' + Re(p)/2 - aF m - (aG/2)(m^2 + u^2),
    Phat = the polynomial of statement_P.txt in p..p'''', their conjugates, u, m and aF, aG, dFG, dGG, eta, aFF, aFFF.
The system is: I constant, Phat = 0.

(V1) On the curve kappa = 1 + (3/10) cos s + (1/5) sin 2s, tau = (2/5) sin s + (1/10) cos 3s, at s0 = 7/10, with m(s0) and
     the constants random: M126's limit objects are K = kappa e^{i Theta} (Theta' = tau), Q = -K'/(2 conj K),
     G = K (m + i u) (so Im(conj K G) = 1), its I3 (Prop 7.10) and its polynomials E1, E2, E3 (Prop 7.12(a), built by
     M126's thin_tube4.py), with al0 := -2 aG I3 (J = 0).  Asserted to 1e-35:
       I3 = I (statement);   4i kappa^-6 E1 = Phat;
       P2 + i P1 = -4u (p' + p^2) I',  u P3 + 4 Re P1 = 8u Im(p' + p^2) I'   (P1 = kappa^-6 E1, P2 = 6 kappa^-3 e^{-3i Theta} E2,
       P3 = E3): so, given I' = 0 and J = 0, E2 = 0 and E3 = 0 follow from E1 = 0.
(V2) Linearisation of the statement at the unit circle (kappa = 1, tau = 0, m = m0), exact in sympy: a mode
     (kappa1, tau1) ~ e^{i nu s} != 0 solves the linearised system, for some values of dFG, dGG, eta, aFF, aFFF that
     also satisfy Phat = 0 on the circle, iff aG = 0 and 384 aF^4 + (64 nu^2 - 16 nu^4) aF^2 + nu^6 = 0 (M126 Props
     7.11(b), 7.12(b) with k0 = 1, Gamma = 1).  Checked: the resultant at aG = 0 symbolically; aG != 0 at random points.
(V3) Helices (kappa, tau constant, tau != 0) solve the statement's system with aF = aG = dFG = dGG = aFFF = 0.
(V4) The circle condition: Phat at p = 0 fixes aFFF and, if aG != 0, aFF - 2 aF eta.
Run: swarm/sw run X59 swarm/X59/brief/check_statement.py
"""
import io
import os
import sys
import random
import contextlib
import sympy as sp
import mpmath as mp

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code'))
sys.path.insert(0, CODE)
mp.mp.dps = 50

# ---------------- the statement
names = 'u m aF aG dFG dGG eta aFF aFFF'.split()
S = {n: sp.Symbol(n) for n in names}
for j in range(6):
    S[f'p{j}'] = sp.Symbol(f'p{j}')
    S[f'q{j}'] = sp.Symbol(f'q{j}')
S['I'] = sp.I
txt = open(os.path.join(HERE, 'statement_P.txt')).read()
Phat = sp.expand(eval(txt.split('=', 1)[1], {}, S))
u, m, aF, aG = S['u'], S['m'], S['aF'], S['aG']
p, q = [S[f'p{j}'] for j in range(6)], [S[f'q{j}'] for j in range(6)]
Istat = u * (p[1] * q[0] + p[0] * q[1]) + (p[0] + q[0]) / 4 - aF * m - aG * (m ** 2 + u ** 2) / 2
print("statement: Phat has %d terms" % len(Phat.as_ordered_terms()))

# ---------------- M126's polynomials
src = open(os.path.join(CODE, 'thin_tube4.py')).read()
g = {'__name__': 'tt4', '__file__': os.path.join(CODE, 'thin_tube4.py')}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index("# ---------------- linearisation at the circle")], g)
E = g['E']


def ev(poly, env):
    tot = mp.mpc(0)
    for mono, cf in poly.d.items():
        t = mp.mpf(cf.numerator) / cf.denominator
        for v, e in mono:
            t *= (mp.mpc(0, 1) if v == 'I' else env[v]) ** e
        tot += t
    return tot


# ---------------- (V1)
s = sp.Symbol('s', real=True)
kap = 1 + sp.Rational(3, 10) * sp.cos(s) + sp.Rational(1, 5) * sp.sin(2 * s)
tau = sp.Rational(2, 5) * sp.sin(s) + sp.Rational(1, 10) * sp.cos(3 * s)
Th = sp.Rational(2, 5) * (1 - sp.cos(s)) + sp.Rational(1, 30) * sp.sin(3 * s)
assert sp.simplify(sp.diff(Th, s) - tau) == 0
K = kap * sp.exp(sp.I * Th)
Kb = kap * sp.exp(-sp.I * Th)
Qf = -sp.diff(K, s) / (2 * Kb)
Qbf = -sp.diff(Kb, s) / (2 * K)
s0 = sp.Rational(7, 10)
random.seed(3)
rnd = lambda: sp.Rational(random.randint(-30, 30), random.randint(1, 9))
cv = {n: rnd() for n in ('aF', 'aG', 'dFG', 'dGG', 'eta', 'aFF', 'aFFF')}
m0 = rnd()
num = lambda e: mp.mpmathify(sp.N(e.subs(s, s0), 60))
u0 = num(1 / kap ** 2)
env = {'K0': num(K), 'Kb0': num(Kb), 'u0': num(1 / K), 'ub0': num(1 / Kb)}
Gv = env['K0'] * (m0 + mp.mpc(0, 1) * u0)
env['G'], env['Gb'] = Gv, mp.conj(Gv)
for j in range(8):
    env[f'Q{j}'] = num(sp.diff(Qf, s, j))
    env[f'Qb{j}'] = num(sp.diff(Qbf, s, j))
for n, v in cv.items():
    env[n] = mp.mpf(v.p) / v.q
# M126's I3 and its derivative (m' = 2 u tau)
absK2 = kap ** 2
I3core = 4 * sp.diff(Qf * Qbf, s) / absK2 - (Kb ** 2 * Qf + K ** 2 * Qbf) / (2 * absK2)
mv = mp.mpf(m0.p) / m0.q
md = num(2 * tau / kap ** 2)
uu, ud = u0, num(sp.diff(1 / kap ** 2, s))
GK = mv + mp.mpc(0, 1) * uu
I3_m126 = num(I3core) - env['aF'] * mp.re(GK) - env['aG'] / 2 * abs(GK) ** 2
I3d_m126 = num(sp.diff(I3core, s)) - env['aF'] * md - env['aG'] * (mv * md + uu * ud)
env['al0'] = -2 * env['aG'] * I3_m126                       # J = 0
pf = sp.diff(kap, s) / kap + sp.I * tau
qf = sp.diff(kap, s) / kap - sp.I * tau
sv = {u: u0, m: mv}
sv.update({sp.Symbol(n): env[n] for n in cv})
for j in range(6):
    sv[p[j]] = num(sp.diff(pf, s, j))
    sv[q[j]] = num(sp.diff(qf, s, j))
evs = lambda e: mp.mpmathify(sp.N(e.subs(sv), 60))
assert abs(I3_m126 - evs(Istat)) < mp.mpf(10) ** -35
print("(V1) I3 (M126) = I (statement) on the test curve: OK  (%s)" % mp.nstr(I3_m126, 12))
E1v, E2v, E3v = ev(E['E1'], env), ev(E['E2'], env), ev(E['E3'], env)
kv = num(kap)
P1 = E1v / kv ** 6
P2 = 6 * E2v / kv ** 3 * mp.exp(-3j * num(Th))
P3 = E3v
Ph = evs(Phat)
assert abs(4j * P1 - Ph) < mp.mpf(10) ** -35, (4j * P1, Ph)
print("(V1) 4i kappa^-6 E1 (M126, with J = 0) = Phat (statement): OK  (%s)" % mp.nstr(Ph, 12))
pp = sv[p[0]]
ppd = sv[p[1]]
lhs1, rhs1 = P2 + 1j * P1, -4 * uu * (ppd + pp ** 2) * I3d_m126
lhs2, rhs2 = uu * P3 + 4 * mp.re(P1), 8 * uu * mp.im(ppd + pp ** 2) * I3d_m126
assert abs(lhs1 - rhs1) < mp.mpf(10) ** -35 and abs(lhs2 - rhs2) < mp.mpf(10) ** -35
print("(V1) P2 + i P1 = -4u(p'+p^2) I' and u P3 + 4 Re P1 = 8u Im(p'+p^2) I' (J = 0): OK  (I' = %s, nonzero test)" % mp.nstr(I3d_m126, 8))

# ---------------- (V2) linearisation at the unit circle
d, nu, A, Ab, B, Bb, Ee, m0s = sp.symbols('delta nu A Ab B Bb Ee m0')
kap1 = A * Ee + Ab / Ee
tau1 = B * Ee + Bb / Ee
Dd = lambda f: sp.expand(sp.I * nu * Ee * sp.diff(f, Ee))          # d/ds on Laurent polynomials in Ee = e^{i nu s}
pl, ql = [], []
f1, f2 = Dd(kap1) + sp.I * tau1, Dd(kap1) - sp.I * tau1          # first-order parts of p and conj p
for j in range(6):
    pl.append(d * f1)
    ql.append(d * f2)
    f1, f2 = Dd(f1), Dd(f2)
m1 = 2 * (B * Ee / (sp.I * nu) - Bb / (sp.I * nu * Ee))
lin = {u: 1 - 2 * d * kap1, m: m0s + d * m1}
for j in range(6):
    lin[p[j]] = pl[j]
    lin[q[j]] = ql[j]
conjP = sp.expand(Phat.subs({sp.I: -sp.I}, simultaneous=True))
conjP = conjP.xreplace({**{p[j]: q[j] for j in range(6)}, **{q[j]: p[j] for j in range(6)}})
assert sp.expand(conjP - sp.conjugate(Phat).xreplace({sp.conjugate(x): x for x in [u, m, aF, aG] + [S[n] for n in ('dFG', 'dGG', 'eta', 'aFF', 'aFFF')]}).xreplace({**{sp.conjugate(p[j]): q[j] for j in range(6)}, **{sp.conjugate(q[j]): p[j] for j in range(6)}})) == 0


def orders(expr):
    e = sp.expand(expr.xreplace(lin))
    return sp.expand(e.coeff(d, 0)), sp.expand(e.coeff(d, 1))


bg, P1lin = orders(Phat)
_, C1lin = orders(conjP)
Id = sp.expand(sp.diff(Istat, u) * 0)   # placeholder (I' is formed below by the chain rule on jets)
# I' as a polynomial in jets: d/ds acts by p_j -> p_{j+1}, q_j -> q_{j+1}, u -> -(p0+q0) u, m -> 2 u tau = -i u (p0 - q0)
Dj = {u: -(p[0] + q[0]) * u, m: -sp.I * u * (p[0] - q[0])}
for j in range(5):
    Dj[p[j]] = p[j + 1]
    Dj[q[j]] = q[j + 1]
Iprime = sp.expand(sum(sp.diff(Istat, v) * dv for v, dv in Dj.items()))
_, I1lin = orders(Iprime)
row = lambda e: (sp.expand(e.coeff(Ee, 1)).coeff(A), sp.expand(e.coeff(Ee, 1)).coeff(B))
rI = row(I1lin)
assert sp.expand(sp.expand(I1lin.coeff(Ee, 1)) - rI[0] * A - rI[1] * B) == 0
v = (rI[1], -rI[0])                                   # kernel of the I'-row
eqs_c = [sp.expand(row(P1lin)[0] * v[0] + row(P1lin)[1] * v[1]), sp.expand(row(C1lin)[0] * v[0] + row(C1lin)[1] * v[1])]
bgc = sp.expand(bg)
unk = [S['dFG'], S['dGG'], S['eta'], S['aFF'], S['aFFF']]
real_eqs = []
for e in eqs_c + [bgc]:
    real_eqs += [sp.expand(sp.re(e.subs({x: sp.Symbol(x.name, real=True) for x in e.free_symbols}))),
                 sp.expand(sp.im(e.subs({x: sp.Symbol(x.name, real=True) for x in e.free_symbols})))]
R = {x.name: sp.Symbol(x.name, real=True) for x in list(S.values()) + [nu, m0s] if isinstance(x, sp.Symbol)}
real_eqs = [sp.expand(e.subs({sp.Symbol(k, real=True): sp.Symbol(k) for k in R})) for e in real_eqs]
real_eqs = [e for e in real_eqs if e != 0]
print("(V2) %d real equations, affine in %s" % (len(real_eqs), [x.name for x in unk]))
for e in real_eqs:
    assert sp.Poly(e, *unk).total_degree() <= 1
Mx = sp.Matrix([[e.coeff(x) for x in unk] + [-e.subs({x: 0 for x in unk})] for e in real_eqs])
Qnu = lambda y, n: 384 * y ** 2 + (64 * n ** 2 - 16 * n ** 4) * y + n ** 6


def consistent(sub):
    Ms = sp.simplify(Mx.subs(sub))
    return Ms[:, :-1].rank(simplify=True) == Ms.rank(simplify=True)


# aG = 0: symbolic elimination
M0 = Mx.subs(aG, 0)
cols = [i for i, x in enumerate(unk) if any(M0[r, i] != 0 for r in range(M0.rows))]
print("    at aG = 0 the unknowns that occur:", [unk[i].name for i in cols])
# consistency: rank of coefficient part vs augmented, via the maximal minors of the augmented matrix
Maug = M0[:, cols + [len(unk)]]
nvar = len(cols)
minors = set()
from itertools import combinations
for rows in combinations(range(Maug.rows), nvar + 1):
    dm = sp.factor(Maug.extract(list(rows), list(range(nvar + 1))).det())
    if dm != 0:
        minors.add(dm)
g0 = None
for dm in minors:
    num_ = sp.numer(sp.together(dm))
    g0 = num_ if g0 is None else sp.gcd(g0, num_)
print("    gcd of the maximal minors of the augmented matrix at aG = 0:", sp.factor(g0))
assert sp.rem(sp.Poly(sp.expand(g0), aF), sp.Poly(Qnu(aF ** 2, nu), aF)).is_zero
print("    it is divisible by Q_nu(aF^2) = 384 aF^4 + (64 nu^2 - 16 nu^4) aF^2 + nu^6: OK")
# the coefficient part has full rank at generic points (so the minors are the consistency conditions)
assert M0[:, cols].subs({aF: 3, nu: 5, m0s: sp.Rational(1, 7)}).rank() == nvar
# exceptional point: nu = 4, aF^2 = 4 + 4 sqrt(3)/3 -> consistent; nearby aF -> inconsistent
yp = 4 + 4 * sp.sqrt(3) / 3
assert sp.simplify(Qnu(yp, 4)) == 0
assert consistent({aG: 0, nu: 4, aF: sp.sqrt(yp), m0s: sp.Rational(2, 3)})
assert not consistent({aG: 0, nu: 4, aF: 2, m0s: sp.Rational(2, 3)})
assert not consistent({aG: 0, nu: 3, aF: 2, m0s: sp.Rational(2, 3)})
print("    nu = 4, aF^2 = 4 + 4/sqrt(3): consistent;  aF = 2 (nu = 4), nu = 3: inconsistent: OK")
random.seed(11)
for t in range(4):
    sub = {aG: rnd() or 1, aF: rnd(), nu: random.randint(1, 8), m0s: rnd()}
    assert not consistent(sub), sub
print("    aG != 0 at 4 random rational points: inconsistent: OK")

# ---------------- (V3) helices
k0s, t0s = sp.symbols('k0 t0', positive=True)
hel = {u: 1 / k0s ** 2, aF: 0, aG: 0, S['dFG']: 0, S['dGG']: 0, S['aFFF']: 0, p[0]: sp.I * t0s, q[0]: -sp.I * t0s}
for j in range(1, 6):
    hel[p[j]] = 0
    hel[q[j]] = 0
assert sp.simplify(Phat.subs(hel)) == 0 and sp.simplify(Iprime.subs(hel)) == 0
print("(V3) helices with aF = aG = dFG = dGG = aFFF = 0 solve I' = 0, Phat = 0 (any m, eta, aFF): OK")
# ---------------- (V4) circles: Phat at p = 0
circ = {x: 0 for x in p + q}
Pc0 = sp.expand(Phat.subs(circ))
assert all(S[n] not in Pc0.free_symbols for n in ('dFG', 'dGG'))
im0 = sp.expand((Pc0 - Pc0.subs(sp.I, -sp.I)) / (2 * sp.I))
re0 = sp.expand((Pc0 + Pc0.subs(sp.I, -sp.I)) / 2)
assert sp.expand(re0.coeff(S['aFFF']) - 4) == 0
assert sp.expand(im0 - 4 * u * aG * (aF * (3 * m ** 2 - u ** 2) + 2 * aG * m * (m ** 2 + u ** 2) + S['aFF'] - 2 * aF * S['eta'])) == 0
print("(V4) on a circle: Re Phat = 4 aFFF + ..., Im Phat = 4u aG (aFF - 2 aF eta + aF(3m^2 - u^2) + 2 aG m (m^2 + u^2)): OK")
print("ALL CHECKS PASSED")
