# Last updated 2026-11-28 01:31 by M114 (Claude Opus 5.5)
"""M114: second reader of ~/Code/astra-AXp/STATEMENT.md (sympy, exact rationals), written from the statement's
text alone: takes an explicit jet (B, psi, P, l) from a JSON file and evaluates every definition of Sections 3-4:
membership of V_L (degrees, parities), (N1)-(N3), the parameters (h0, g0, s0, p0, l0), the conditions of stage <= L
(coefficients of degree <= L-2 of R1, R2, R3, R4) and the line quantities s_1, n_2, n_3 (Taylor coefficients of
s(x) = S_u(e_x, B x e_x) and m(x) = c(psi)(u_y + i u_z) on the x-axis).  The jet files come from cartelim.py (JET=...):
a random exact point of the engine's stage-L variety, with the engine's values of s1, nr2, ni2, nr3, ni3.
Negative controls: one coefficient of B_x, of psi or of P changed, and the conditions must no longer all vanish.
Usage: statement_check.py jet.json"""
import sys, json
import sympy as sp

x, y, z, t = sp.symbols('x y z t')
X = (x, y, z)
jet = json.load(open(sys.argv[1]))
L = jet['L']
par = {k: sp.Rational(v) for k, v in jet['parameters'].items()}


def mk(terms):
    return sp.Poly(sum(sp.Rational(c) * x ** m[0] * y ** m[1] * z ** m[2] for m, c in terms), *X, domain='QQ')


def trunc(p, d):
    return sp.Poly.from_dict({m: c for m, c in p.as_dict().items() if sum(m) <= d}, *X, domain='QQ') if p.as_dict() \
        else sp.Poly(0, *X, domain='QQ')


def tmul(a, b, d):
    return trunc(trunc(a, d) * trunc(b, d), d)


def check_jet(Bc, psic, Pc, lc, verbose=True):
    """returns (all conditions of stage <= L vanish, info)"""
    B = [mk(Bc[i]) for i in range(3)]
    psi = mk(psic)
    P = [sp.Rational(c) for c in Pc]
    l = [sp.Rational(c) for c in lc]
    info = {}
    # V_L: degrees and parities
    info['V_L'] = (all(b.total_degree() <= L - 1 for b in B) and psi.total_degree() <= L - 1 and len(P) <= L + 1
                   and len(l) <= L + 1)
    par_ok = True
    for f, sgn in ((B[0], -1), (B[1], 1), (B[2], 1), (psi, 1)):
        g = sp.Poly(f.as_expr().subs({y: -y, z: -z}, simultaneous=True), *X, domain='QQ')
        par_ok &= (g - sgn * f).is_zero
    info['parities'] = par_ok
    at0 = lambda f: f.as_expr().subs({x: 0, y: 0, z: 0})
    d = lambda f, v: f.diff(v)
    info['N1'] = (at0(B[0]), at0(B[1]), at0(B[2])) == (0, 1, 0)
    info['N2'] = at0(d(B[1], x)) == 1
    info['N3'] = at0(psi) == 0 and at0(d(psi, x)) == 0
    D = L - 2
    F = trunc(B[0] ** 2 + B[1] ** 2 + B[2] ** 2, D + 1)
    gp = [d(psi, v) for v in X]
    cross = lambda A, C, dd: [tmul(A[1], C[2], dd) - tmul(A[2], C[1], dd), tmul(A[2], C[0], dd) - tmul(A[0], C[2], dd),
                              tmul(A[0], C[1], dd) - tmul(A[1], C[0], dd)]
    G = [trunc(B[i], D + 1) + cross(gp, B, D + 1)[i] for i in range(3)]
    curl = [d(B[2], y) - d(B[1], z), d(B[0], z) - d(B[2], x), d(B[1], x) - d(B[0], y)]
    def compose(coefs):                          # P(psi) to degree D (Horner, truncated)
        out = sp.Poly(0, *X, domain='QQ')
        for c in reversed(coefs):
            out = tmul(out, psi, D) + sp.Poly(c, *X, domain='QQ')
        return out
    Pp, lp = compose(P), compose(l)
    R1 = [tmul(F, curl[i], D) + tmul(Pp, G[i], D) + tmul(lp, tmul(F, B[i], D), D) for i in range(3)]
    R2 = trunc(d(B[0], x) + d(B[1], y) + d(B[2], z), D)
    R3 = trunc(sum((tmul(B[i], gp[i], D) for i in range(3)), sp.Poly(0, *X, domain='QQ')), D)
    gF = [d(F, v) for v in X]
    R4 = trunc(sum((tmul(G[i], gF[i], D) for i in range(3)), sp.Poly(0, *X, domain='QQ')), D)
    res = R1 + [R2, R3, R4]
    nonzero = [(k, m) for k, r in zip(('R1x', 'R1y', 'R1z', 'R2', 'R3', 'R4'), res) for m, c in r.as_dict().items()
               if c != 0]
    info['conditions'] = 6 * sum((k + 1) * (k + 2) // 2 for k in range(D + 1))    # monomials of degree <= L-2, 6 residuals
    info['non-zero conditions'] = len(nonzero)
    # line quantities: u = G/F to degree D (F(0) = 1)
    Fm1 = F - sp.Poly(1, *X, domain='QQ')
    invF = sp.Poly(1, *X, domain='QQ'); pw = sp.Poly(1, *X, domain='QQ')
    for j in range(1, D + 1):
        pw = tmul(pw, -Fm1, D); invF = invF + pw
    u = [tmul(G[i], invF, D) for i in range(3)]
    online = lambda f: sp.expand(f.as_expr().subs({y: 0, z: 0}))
    Sxy = (d(u[0], y) + d(u[1], x)) * sp.Rational(1, 2)
    Sxz = (d(u[0], z) + d(u[2], x)) * sp.Rational(1, 2)
    s_x = sp.expand(online(B[2]) * online(Sxy) - online(B[1]) * online(Sxz))
    Lam = sum(l[k] * t ** (k + 1) / (k + 1) for k in range(len(l)))          # int_0^t l
    cps = sp.series(sp.exp(Lam.subs(t, online(psi))), x, 0, 5).removeO()
    m_x = sp.expand(cps * (online(u[1]) + sp.I * online(u[2])))
    co = lambda e, k: sp.expand(e).coeff(x, k)
    info['h0'] = -at0(d(B[2], x)); info['g0'] = -2 * at0(d(d(psi, z), z)); info['s0'] = co(s_x, 0)
    info['p0'] = P[0] if P else 0; info['l0'] = l[0] if l else 0
    info['s1'] = co(s_x, 1)
    info['n0'] = co(m_x, 0)
    for k in (2, 3):
        info['nr%d' % k], info['ni%d' % k] = sp.re(co(m_x, k)), sp.im(co(m_x, k))
    info['psi_xx(0)'] = at0(d(d(psi, x), x))
    return not nonzero, info, nonzero


ok_c, info, nz = check_jet(jet['B'], jet['psi'], jet['P'], jet['l'])
print('stage L = %d jet over' % L, {k: str(v) for k, v in par.items()})
for k in ('V_L', 'parities', 'N1', 'N2', 'N3'):
    print('  %-8s %s' % (k, info[k]))
print('  conditions of stage <= L: %d coefficients (monomials of degree <= L-2 in R1x..R4), %d non-zero' % (info['conditions'], info['non-zero conditions']))
good = ok_c and all(info[k] for k in ('V_L', 'parities', 'N1', 'N2', 'N3'))
for k in ('h0', 'g0', 's0', 'p0', 'l0'):
    e = info[k] == par[k]
    print('  parameter %s = %s (expected %s): %s' % (k, info[k], par[k], 'OK' if e else 'FAIL'))
    good &= e
hh = par['h0'] + (par['p0'] + par['l0']) / 2
e = info['psi_xx(0)'] == -(par['g0'] / 2 - 2 * hh + 2 * par['s0'])
print('  d_x^2 psi(0) = -(g0/2 - 2 hh + 2 s0): %s' % ('OK' if e else 'FAIL')); good &= e
e = info['n0'] == 1
print('  n_0 = m(0) = 1: %s' % ('OK' if e else 'FAIL')); good &= e
for k, v in jet['engine'].items():
    if k in info:
        e = info[k] == sp.Rational(v)
        print('  %s = %s (engine %s): %s' % (k, info[k], v, 'OK' if e else 'FAIL'))
        good &= e
# negative controls
import copy
for label, mod in (('B_x top coefficient', 'B'), ('psi coefficient of degree L-1', 'psi'), ('P coefficient p_1', 'P')):
    Bc, psic, Pc = copy.deepcopy(jet['B']), copy.deepcopy(jet['psi']), list(jet['P'])
    if mod == 'B':
        Bc[0].append([[L - 2, 1, 0], '1'])
    elif mod == 'psi':
        psic.append([[L - 3, 2, 0], '1'])
    else:
        Pc[1] = str(sp.Rational(Pc[1]) + 1)
    okn, _, nzn = check_jet(Bc, psic, Pc, jet['l'])
    print('  negative control (%s changed): %s non-zero conditions -> %s' % (label, len(nzn), 'OK' if not okn else 'FAIL'))
    good &= not okn
print('M114 STATEMENT CHECK (%s): %s' % (sys.argv[1], 'ALL OK' if good else 'FAILED'))
sys.exit(0 if good else 3)
