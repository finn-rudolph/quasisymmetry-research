"""X36's exact rational stage-8 jet with pressure (non-symmetric: zero normalised strain along the line but v0'' != 0;
swarm/X36/runs/Bbasic_Q_L8_counterexample.json; M19's Cartesian one-system, C(p) = sum c_k p^k, D(p) = sum d_k p^k)
against the line system of this lane: its line functions must satisfy E4 = 0 through X^3 and the three E6 = 0 through X^1
(stage 8 determines exactly these orders), s^ = 0 through X^6, and m_v''(0) = v_y,xx + i v_z,xx = -120 + 6 i."""
import json, sys
from fractions import Fraction as Fr
import sympy as sp
from flint import fmpq_series, fmpq, ctx as fctx
from plib import *
d = json.load(open(os.path.join(HERE, '..', 'X36', 'runs', 'Bbasic_Q_L8_counterexample.json')))
x, y, z, pp = sp.symbols('x y z p')
p = 0; Bv = [0, 0, 0]; Cp = 0; Dp = 0
for t in d['terms']:
    v = sp.Rational(t['value'])
    if t['name'] == 'p':
        i, j, k = t['monomial']; p += v * x ** i * y ** j * z ** k
    elif t['name'] == 'B':
        i, j, k = t['monomial']; Bv[t['component']] += v * x ** i * y ** j * z ** k
    elif t['name'] == 'c':
        Cp += v * pp ** t['monomial']
    else:
        Dp += v * pp ** t['monomial']
NX = 9
fctx.cap = NX
def ser(e):
    """sympy expression in x -> fmpq_series"""
    P = sp.Poly(sp.series(e, x, 0, NX).removeO(), x)
    co = [sp.Rational(c) for c in reversed(P.all_coeffs())]
    return fmpq_series([fmpq(int(c.p), int(c.q)) for c in co])
on = {y: 0, z: 0}
p0 = p.subs(on)
C0 = Cp.subs(pp, p0)
a = ser(-sp.diff(p0, x) / C0)
q = ser((sp.diff(p, y, 2) + sp.diff(p, z, 2)).subs(on) / (4 * C0))
By, Bz = ser(Bv[1].subs(on)), ser(Bv[2].subs(on))
assert Bv[0].subs(on) == 0
b2 = By * By + Bz * Bz
ib2 = b2.inv()
# c_1 = By - i Bz;  lambda = c_1'/c_1 = (c_1' conj c_1)/b^2
dBy, dBz = By.derivative(), Bz.derivative()
k = (dBy * By + dBz * Bz) * ib2
h = (-dBz * By + dBy * Bz) * ib2
dl = lambda f: sp.expand(Cp * sp.diff(f, pp))           # d/dpsi = C d/dp
Pk, lk = [], []
fP, fl = Cp, Dp
for j in range(7):
    Pk.append(ser(fP.subs(pp, p0)) * ib2); lk.append(ser(fl.subs(pp, p0)))
    fP, fl = dl(fP), dl(fl)
one = fmpq_series([1])
K = k - a * Pk[0]
half = fmpq(1, 2)
sh = h + a.derivative() * half + q * 2 - K * a + (one - a * a) * (Pk[0] + lk[0]) * half
print('s^ along the line: coefficients X^0..X^6 =', sh.coeffs()[:7] if sh.coeffs() else [], '(must be zero)')
ok = all(c == 0 for c in (sh.coeffs() + [fmpq(0)] * 7)[:7])
# m_v'/m_v = -a l0 - i a'/(1 - i a) - lambda
Q = (one + a * a).inv()
da = a.derivative()
pr = -(a * lk[0]) + a * da * Q - k
pi = -(da * Q) - h
Ir, Ii = pr.integral(), pi.integral()
er = Ir.exp()
mr0, mi0 = Fr(-1), Fr(1)                                # m_v(0) = (1 - i a(0))/c_1(0) = -1 + i  (a(0) = -1, c_1(0) = -i)
assert a.coeffs()[0] == -1 and By.coeffs() == [] or By.coeffs()[0] == 0
cr, ci = er * Ii.cos(), er * Ii.sin()
mr = cr * fmpq(-1) - ci * fmpq(1)
mi = ci * fmpq(-1) + cr * fmpq(1)
m2 = (mr.derivative().derivative().coeffs()[0], mi.derivative().derivative().coeffs()[0])
print("m_v''(0) =", m2, "(X36: v_y,xx = -120, v_z,xx = 6)")
ok = ok and m2[0] == -120 and m2[1] == 6
B, cond, extra = run_engine(6)
val = {'K0': K, 'Q': Q}
cur = k
for i in range(1, B.nk + 1):
    cur = cur.derivative(); val['k%d' % i] = cur
for nm, f0 in (('h', h), ('a', a), ('q', q)):
    cur = f0
    for i in range(7):
        val['%s%d' % (nm, i)] = cur
        cur = cur.derivative()
for j in range(7):
    val['P%d' % j] = Pk[j]; val['l%d' % j] = lk[j]
def evalpoly(f):
    out = fmpq_series([0])
    for mon, co in f.to_dict().items():
        term = None
        for i, e in enumerate(mon):
            for _ in range(e):
                term = val[B.names[i]] if term is None else term * val[B.names[i]]
        out = out + (term * co if term is not None else fmpq_series([co]))
    return out
for nm, E in cond.items():
    E2, e = clearKI(B, E)
    co = evalpoly(E2).coeffs()
    nord = 4 if nm.startswith('E4') else 2
    co = (co + [fmpq(0)] * 9)[:nord + 1]
    good = all(c == 0 for c in co[:nord])
    print('%s on the jet: coefficients X^0..X^%d zero: %s;  first coefficient beyond the stage: %s' % (nm, nord - 1, good, 'non-zero' if co[nord] != 0 else 'zero'))
    ok = ok and good
print('X36 STAGE-8 JET:', 'ALL OK' if ok else 'FAILED')
