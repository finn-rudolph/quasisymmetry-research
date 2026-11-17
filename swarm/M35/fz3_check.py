"""End-to-end check of the pressure Lemma F table on the NONLINEAR conditions (exact rationals).
Random rational parameters (h0, g0, p0, l0, a_2.., p_1.., l_1..), random perturbation
    m_v = (1 + p X)(1 + nu),  nu = nu0 X^(j+2) + nu1 X^(j+3),   s^ = sig0 X^j + sig1 X^(j+1)
are inserted in the closed-form conditions E4, E6_* (engine polynomials, KI cleared); the lowest Taylor coefficients of
the results are compared with the linear table of cross.py (pickle with symbolic parameters), below the remainder
orders of rem.py:  E4: X^(j+e) with j + e < 2j - 1 (2j if sig0 = 0);  E6: j + e < 2j - 3 (2j - 2 if sig0 = 0)."""
import sys, pickle, os, random
from fractions import Fraction as Fr
from flint import fmpq_series, fmpq, fmpq_mpoly_ctx, Ordering, ctx as fctx
from plib import *
jlist = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else [2, 3, 4]
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
B, cond, extra = run_engine(6)
d = pickle.load(open(os.path.join(HERE, 'runs', 'crossF_K3_NA12_NP11_v0.pkl'), 'rb'))
rn = d['rn']
R = fmpq_mpoly_ctx.get(rn, Ordering.degrevlex)
tab = {nm: {k: R.from_dict(v) for k, v in t.items()} for nm, t in d['res'].items()}
def S(lst):
    return fmpq_series([fmpq(Fr(x).numerator, Fr(x).denominator) for x in lst])
def rq(rng):
    return Fr(rng.randint(-5, 5), rng.randint(1, 4))
allok = True
for j in jlist:
  for zero_s0 in (False, True):
    rng = random.Random(seed * 100 + j)
    T = j + 9
    fctx.cap = T + 1
    par = {'h0': rq(rng), 'g0': rq(rng) or Fr(1), 'p0': rq(rng), 'l0': rq(rng)}
    for i in range(2, max(T + 2, 13)):
        par['a%d' % i] = rq(rng)
    for i in range(1, 13):
        par['p%d' % i] = rq(rng); par['l%d' % i] = rq(rng)
    sig = [Fr(0) if zero_s0 else rq(rng) or Fr(1), rq(rng)]
    nu = [(rq(rng), rq(rng)), (rq(rng), rq(rng))]
    a1 = par['g0'] / 2 - 2 * par['h0'] - (par['p0'] + par['l0'])
    pim = -a1 - par['h0']
    X = S([0, 1]); one = S([1])
    a = S([0, a1] + [par['a%d' % i] for i in range(2, T + 1)])
    dpsi = -a.integral()
    def prof(nm, k):
        out = S([par['%s%d' % (nm, k)]]); pw = one; f = 1
        for n in range(1, T // 2 + 2):
            pw = pw * dpsi; f *= n
            if k + n <= 12:
                out = out + pw * fmpq(Fr(par['%s%d' % (nm, k + n)], f).numerator, Fr(par['%s%d' % (nm, k + n)], f).denominator)
        return out
    # complex series as pairs
    def cmul(u, v):
        return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])
    def cinv(u):
        dd = (u[0] * u[0] + u[1] * u[1]).inv()
        return (u[0] * dd, -u[1] * dd)
    ms = (S([1, -1]), S([0, pim]))
    nus = (S([0] * (j + 2) + [nu[0][0], nu[1][0]]), S([0] * (j + 2) + [nu[0][1], nu[1][1]]))
    m = cmul(ms, (one + nus[0], nus[1]))
    pi = cmul((m[0].derivative(), m[1].derivative()), cinv(m))
    Q = (one + a * a).inv()
    l = [prof('l', k) for k in range(7)]
    lam_a = cmul((S([0]), -a.derivative()), cinv((one, -a)))       # -i a'/(1 - i a)
    k = -(a * l[0]) + lam_a[0] - pi[0]
    h = lam_a[1] - pi[1]
    cc2 = (-(a * l[0]).integral() * 2).exp()                       # (c/c(x0))^2
    b2 = cc2 * (one + a * a) * (m[0] * m[0] + m[1] * m[1]).inv()
    P = [prof('p', kk) * b2.inv() for kk in range(7)]
    K = k - a * P[0]
    sg = S([0] * j + sig)
    q = (sg - h - a.derivative() * fmpq(1, 2) + K * a - (one - a * a) * (P[0] + l[0]) * fmpq(1, 2)) * fmpq(1, 2)
    val = {'K0': K, 'Q': Q}
    cur = k
    for i in range(1, B.nk + 1):
        cur = cur.derivative(); val['k%d' % i] = cur
    for nm, f0 in (('h', h), ('a', a), ('q', q)):
        cur = f0
        for i in range(7):
            val['%s%d' % (nm, i)] = cur
            cur = cur.derivative()
    for kk in range(7):
        val['P%d' % kk] = P[kk]; val['l%d' % kk] = l[kk]
    def evalpoly(f):
        out = S([0])
        pw = {}
        for mon, co in f.to_dict().items():
            term = None
            for i, e in enumerate(mon):
                if e:
                    key = (i, e)
                    if key not in pw:
                        pw[key] = val[B.names[i]] if e == 1 else pw[(i, e - 1)] * val[B.names[i]] if (i, e - 1) in pw else None
                        if pw[key] is None:
                            s = val[B.names[i]]; acc = s
                            pw[(i, 1)] = s
                            for ee in range(2, e + 1):
                                acc = acc * s; pw[(i, ee)] = acc
                    term = pw[key] if term is None else term * pw[key]
            out = out + (term * co if term is not None else S([co]))
        return out
    # predicted leading coefficients
    pv = {'j': Fr(j)}
    pv.update({n: par[n] for n in rn if n != 'j'})
    def num(c):
        return c(*[fmpq(pv[n].numerator, pv[n].denominator) for n in rn]) if not c.is_zero() else fmpq(0)
    nuc = [complex(0)] * 2
    M0 = ((j + 2) * (j + 1) * nu[0][0], (j + 2) * (j + 1) * nu[0][1])
    # M1 = (j+3)(j+2) nu1 + 2 p (j+2) nu0, p = -1 + i pim
    M1 = ((j + 3) * (j + 2) * nu[1][0] + 2 * (j + 2) * (-nu[0][0] - pim * nu[0][1]),
          (j + 3) * (j + 2) * nu[1][1] + 2 * (j + 2) * (-nu[0][1] + pim * nu[0][0]))
    unk = {('sg', 0): sig[0], ('sg', 1): sig[1], ('Mr', 0): M0[0], ('Mi', 0): M0[1], ('Mr', 1): M1[0], ('Mi', 1): M1[1]}
    msg = []
    for nm, E in cond.items():
        E2, e = clearKI(B, E)
        ser = evalpoly(E2)
        co = ser.coeffs()
        co = co + [fmpq(0)] * (T + 1 - len(co))
        rem = (2 * j if zero_s0 else 2 * j - 1) if nm.startswith('E4') else (2 * j - 2 if zero_s0 else 2 * j - 3)
        emin = min(kk[0] for kk in tab[nm])
        ok = all(co[t] == 0 for t in range(0, max(j + emin, 0)))
        ncheck = 0
        for ex in range(emin, 2):
            if j + ex < 0 or j + ex >= rem or (ex == 1) or (ex == 0 and not nm.startswith('E4')):
                continue
            # the table needs unknowns with t <= 1 only at these orders (t = 2 enters at e >= emin + 2 with sg_2 = 0 here)
            pred = fmpq(0)
            for (e2, u, t), c in tab[nm].items():
                if e2 == ex and (u, t) in unk:
                    pred = pred + num(c) * fmpq(unk[(u, t)].numerator, unk[(u, t)].denominator)
            ok = ok and (co[j + ex] == pred)
            ncheck += 1
        msg.append('%s: %d coeff. %s' % (nm[:7], ncheck, 'ok' if ok else 'MISMATCH'))
        allok = allok and ok
    print('j = %d, sig0 %s: ' % (j, '= 0' if zero_s0 else '!= 0') + '; '.join(msg), flush=True)
print('TABLE VS NONLINEAR EQUATIONS:', 'ALL OK' if allok else 'FAILED')
