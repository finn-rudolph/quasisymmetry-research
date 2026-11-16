"""Independent verification of FOURTH-order quasisymmetry (P5 complete) on a G = 0 axis with pressure and current.

Point: A = 3/2, (I2, nu) a real root of F4 = D4 = 0 (50 digits).  Constants of orders 2, 3, 4 from the exact solution
formulas (re-derived here).  Then direct substitution of x = x0 + sum_{n<=5} r^n V_n, beta = sum_{n<=3} r^n beta_n into
E1..E5:  E1 = O(r^5), E2 = O(r^6), E3 = O(r^6), E4 = O(r^6), E5 = O(r^4).  Control: A changed by 1e-3 at fixed (I2, nu).
"""
import sympy as sp, mpmath as mp, pickle, sys, time
from flint import fmpq
from engine_g0 import EngineG0
mp.mp.dps = 60
t0 = time.time()
R = sp.Rational
E = EngineG0()
g = E.g
u_, v_ = E.u, E.v
Bdict = {1: u_, 2: g['b20'] * u_ * u_ + g['b11'] * u_ * v_ + g['b02'] * v_ * v_,
         3: g['c30'] * u_ ** 3 + g['c21'] * u_ * u_ * v_ + g['c12'] * u_ * v_ * v_ + g['c03'] * v_ ** 3,
         4: g['e40'] * u_ ** 4 + g['e31'] * u_ ** 3 * v_ + g['e22'] * u_ * u_ * v_ * v_ + g['e13'] * u_ * v_ ** 3 + g['e04'] * v_ ** 4,
         5: E.zero}
E.setB(Bdict); E.first_order()
c2, Q2 = E.level(2); c3, Q3 = E.level(3); c4, Q4 = E.level(4)
V5 = E.reconstruct(5)
print('engine done %.0fs' % (time.time() - t0), flush=True)
syms = {n: sp.Symbol(n) for n in E.names}
def tosym(p):
    tot = 0
    for m, c in p.to_dict().items():
        term = R(int(c.p), int(c.q))
        for i, e in enumerate(m):
            if e:
                term *= syms[E.names[i]] ** int(e)
        tot += term
    return tot
nu, A, I2 = syms['nu'], syms['A'], syms['I2']
sol3 = {syms[k] if k in syms else sp.Symbol(k): sp.sympify(v) for k, v in pickle.load(open('swarm/M23/runs/g0_level3_sol.pkl', 'rb')).items()}
for _ in range(3):
    sol3 = {k: sp.sympify(v).subs(sol3) for k, v in sol3.items()}
# level-4 constants: e13 = e31 = c03 (gauge value c03), (e40, e22, e04, pp2) from 4 even equations
eq4 = {k: sp.sympify(v) for k, v in pickle.load(open('swarm/M23/runs/g0_level4_eqs.pkl', 'rb')).items()}
X = [syms[n] for n in ('e40', 'e22', 'e04', 'pp2')]
lin = [eq4[k] for k in ("('Q4', 0, 0)", "('Q4', 2, 0)", "('c2', 0, 0)", "('c3', 1, 1)")]
s4 = sp.solve(lin, X, dict=True)[0]
s4 = {k: v.subs(sol3) for k, v in s4.items()}
cr = pickle.load(open('swarm/M23/runs/g0_level4_curve.pkl', 'rb'))
F4, D4 = sp.sympify(cr['F4']), sp.sympify(cr['D4'])
Aval = mp.mpf(3) / 2
f = lambda i2, n: (sp.lambdify((nu, A, I2), F4, 'mpmath')(n, Aval, i2), sp.lambdify((nu, A, I2), D4, 'mpmath')(n, Aval, i2))
i2v, nuv = mp.findroot(f, (mp.mpf('0.3721432131'), mp.mpf('0.7597458817')))
print('point: A = 3/2, I2 =', mp.nstr(i2v, 30), ' nu =', mp.nstr(nuv, 30))

def numeric_constants(Av, i2, n, c03v=mp.mpf(1) / 7):
    base = {A: Av, I2: i2, nu: n, syms['c03']: c03v}
    out = {}
    for k, v in sol3.items():
        out[k] = sp.lambdify(list(base.keys()), v, 'mpmath')(*base.values()) if not isinstance(v, (int,)) else mp.mpf(v)
    out[syms['c03']] = c03v
    for k, v in s4.items():
        out[k] = sp.lambdify(list(base.keys()), v, 'mpmath')(*base.values())
    out[syms['e13']] = c03v; out[syms['e31']] = c03v
    out[syms['j4']] = mp.mpf(0)
    out.update(base)
    return out

def check(Av, i2, n, label):
    cs = numeric_constants(Av, i2, n)
    s, r, th = sp.symbols('s r theta')
    Bc = sp.sqrt(sp.Float(str(Av ** 2 - 1), 60))
    Af = sp.Float(str(Av), 60); nf = sp.Float(str(n), 60); i2f = sp.Float(str(i2), 60)
    kap = sp.sqrt(Af + Bc * sp.cos(2 * nf * s)); tau = i2f - nf / kap ** 2
    loc = {syms['L']: 1 / kap, syms['k0']: kap, syms['k1']: sp.diff(kap, s), syms['nui']: 1 / nf,
           syms['u']: sp.cos(th), syms['v']: sp.sin(th)}
    csf = {k: sp.Float(str(v), 60) for k, v in cs.items()}
    def ev(p):
        return tosym(E.red(p)).subs(csf).subs(loc)
    Vs = {1: E.V[1], 2: E.V[2], 3: E.V[3], 4: E.V[4], 5: V5}
    comp = [sum(r ** k * ev(Vs[k][i]) for k in range(1, 6)) for i in range(3)]
    def d_s(W):
        return [sp.diff(W[0], s) - tau * W[1] + kap * W[2], sp.diff(W[1], s) + tau * W[0], sp.diff(W[2], s) - kap * W[0]]
    xs = d_s(comp); xs[2] = xs[2] + 1
    xr = [sp.diff(c, r) for c in comp]; xt = [sp.diff(c, th) for c in comp]
    Bm = 1 + sum(r ** k * ev(Bdict[k]) for k in range(1, 5))
    C = lambda name: csf[syms[name]]
    pp, pp2, j2, I4 = C('pp'), C('pp2'), C('j2'), C('I4')
    G2 = -pp / 2 - nf * i2f
    GI4 = j2 * i2f / 2 - (pp / 4) * (R(3, 2) - C('b20') - C('b02') - pp / 2) - pp2 / 4
    G4 = GI4 - nf * I4 - j2 * i2f
    Gp = 1 + G2 * r ** 2 + G4 * r ** 4; Ip = i2f * r ** 2 + I4 * r ** 4; io = nf + j2 * r ** 2
    Sg = (Gp + io * Ip) / Bm ** 2
    beta = sum(r ** k * ev(E.beta[k]) for k in (1, 2, 3))
    Dx = [xs[i] + io * xt[i] for i in range(3)]
    dot = lambda a, b: sum(a[i] * b[i] for i in range(3))
    det = xr[0] * (xt[1] * xs[2] - xt[2] * xs[1]) - xr[1] * (xt[0] * xs[2] - xt[2] * xs[0]) + xr[2] * (xt[0] * xs[1] - xt[1] * xs[0])
    Gpsi = 2 * G2 + 4 * G4 * r ** 2; Ipsi = 2 * i2f + 4 * I4 * r ** 2; ppsi = pp + pp2 * r ** 2
    Es = {'E1': (dot(Dx, xr) - r * beta * Sg, 5), 'E2': (dot(Dx, xt) - Ip * Sg, 6), 'E3': (dot(Dx, xs) - Gp * Sg, 6),
          'E4': (det - r * Sg, 6), 'E5': (io * sp.diff(beta, th) - Gpsi - io * Ipsi - ppsi * Sg, 4)}
    out = []
    for k, (e, order) in Es.items():
        fn = sp.lambdify((r, th, s), e, 'mpmath')
        vals = [fn(rr, mp.mpf('0.7'), mp.mpf('0.4')) / rr ** order for rr in (mp.mpf(10) ** -6, mp.mpf(10) ** -7)]
        out.append('%s/r^%d: %s, %s' % (k, order, mp.nstr(vals[0], 5), mp.nstr(vals[1], 5)))
    print(label, ' | '.join(out), flush=True)

check(Aval, i2v, nuv, 'on the curve :')
check(Aval + mp.mpf('0.001'), i2v, nuv, 'A + 1e-3    :')
print('time %.0fs' % (time.time() - t0))
