"""Referee of M277: the vacuum conic (Theorem C) in M126's chart, an engine independent of X31, X162, X87, X151.

M126's near-axis hierarchy (swarm/M126/lane/code/level4.py) builds the vacuum potential chi in Bishop coordinates and
gives the level-3 condition C3 and the level-4 residuals w11, e03, e12 (with sextupole and octupole eliminated) as
polynomials in K, Kb, g, gb, 1/K, 1/Kb, the jets Q_j, Qb_j, and the constants hF, hFF, omF, omG, hFFF, lFF, lFG, lGG.

Input from M277: only the axis and the conic's first-order datum,
    kappa^2 = A + e cos(2 om (s - s0)), tau = J - om/kappa^2, sigma = kappa'/(om kappa), e = sqrt(A^2 - 1),
at the lane's 50-digit vacuum point (A, s = om/n, n^2) with J = (om - n) A (I2 = 0).
The level-2 dictionary (M126 Theorem 3(b)) is NOT assumed: the script tests the candidates a = +-sigma,
om0 = -+n, hF = -n^2 by the level-2 Riccati equation of M126 and the identity g' = hF K - 2 gb Q (L2) on series.
The constants of levels 3 and 4 are SOLVED (least squares over several base points s0), not taken from the lane.

Everything is mpmath at 60 digits; jets by truncated Taylor series in t = s - s0 (order NT).
Controls: (+) a Killing helix (constant kappa, tau, sigma), (-) the vacuum point with n perturbed by 1e-3
(J = (om - n) A kept, so I2 = 0 but pp != 0).
Usage: python m126_conic.py
"""
import sys
import time
from fractions import Fraction

import mpmath as mp

sys.path.insert(0, 'swarm/M126/lane/code')
import dalg  # noqa: E402
import level4  # noqa: E402

mp.mp.dps = 60
NT = 14
T0 = time.time()


def log(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ truncated Taylor series (lists of mpc)
def smul(a, b):
    out = [mp.mpc(0)] * NT
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j in range(NT - i):
            out[i + j] += x * b[j]
    return out


def sinv(a):
    out = [mp.mpc(0)] * NT
    out[0] = 1 / a[0]
    for k in range(1, NT):
        out[k] = -sum(a[j] * out[k - j] for j in range(1, k + 1)) / a[0]
    return out


def sexp(a):          # exp of a series, a[0] arbitrary
    out = [mp.mpc(0)] * NT
    out[0] = mp.exp(a[0])
    da = [(k + 1) * a[k + 1] for k in range(NT - 1)] + [mp.mpc(0)]
    for k in range(1, NT):                 # f' = a' f
        out[k] = sum(da[j] * out[k - 1 - j] for j in range(k)) / k
    return out


def ssqrt(a):
    out = [mp.mpc(0)] * NT
    out[0] = mp.sqrt(a[0])
    for k in range(1, NT):
        out[k] = (a[k] - sum(out[j] * out[k - j] for j in range(1, k))) / (2 * out[0])
    return out


def sder(a):
    return [(k + 1) * a[k + 1] for k in range(NT - 1)] + [mp.mpc(0)]


def sint(a):
    return [mp.mpc(0)] + [a[k] / (k + 1) for k in range(NT - 1)]


def sconj(a):
    return [mp.conj(x) for x in a]


def sc(c):
    return [mp.mpc(c)] + [mp.mpc(0)] * (NT - 1)


def sadd(*xs):
    return [sum(v) for v in zip(*xs)]


def sscale(a, c):
    return [c * x for x in a]


def cos_series(w, ph):   # cos(w t + ph)
    return [mp.mpc(mp.cos(ph + k * mp.pi / 2) * w ** k / mp.factorial(k)) for k in range(NT)]


# ------------------------------------------------------------------ the polynomials of M126
d = level4.compute(3, verbose=False)
POLYS = {k: d[k] for k in ('C3', 'w11', 'e03', 'e12')}
CONSTS = ('hF', 'hFF', 'omF', 'omG', 'hFFF', 'lFF', 'lFG', 'lGG')
log('M126 polynomials: ' + ', '.join('%s %d terms' % (k, v.nterms()) for k, v in POLYS.items()),
    '(%.1f s)' % (time.time() - T0))
jmax = max(int(v[1:]) if v[0] == 'Q' and v[1:].isdigit() else
           (int(v[2:]) if v[:2] == 'Qb' and v[2:].isdigit() else 0) for p in POLYS.values() for v in p.vars())
log('highest jet of Q used:', jmax)


def ev(p, env):
    tot = mp.mpc(0)
    for m, c in p.d.items():
        t = mp.mpf(c.numerator) / c.denominator
        for v, e in m:
            t *= (mp.mpc(0, 1) if v == 'I' else env[v]) ** e
        tot += t
    return tot


# ------------------------------------------------------------------ axis data -> jets of K, g, Q at s0
def jets_from_axis(kap2, tau, aser, om0):
    """kap2, tau, a: real series in t. Returns env (without constants) and the level-2 data."""
    kap = ssqrt(kap2)
    dkap = sder(kap)
    ikap = sinv(kap)
    ik2 = sinv(kap2)
    theta = sint(tau)                                           # Theta(s0) = 0
    eith = sexp(sscale(theta, mp.mpc(0, 1)))
    K = smul(kap, eith)
    Kb = sconj(K)
    # M126 Theorem 3(b): Re Qt = -(kappa'/kappa + om0 a)/2, Im Qt = (om0/kappa^2 - tau)/2; Q = Qt K / Kb
    reQ = sscale(sadd(smul(dkap, ikap), sscale(aser, om0)), mp.mpf(-1) / 2)
    imQ = sscale(sadd(sscale(ik2, om0), sscale(tau, -1)), mp.mpf(1) / 2)
    Qt = sadd(reQ, sscale(imQ, mp.mpc(0, 1)))
    Q = smul(Qt, smul(eith, eith))
    g = sadd(sder(K), sscale(smul(Kb, Q), 2))
    env = {'K0': K[0], 'Kb0': Kb[0], 'g0': g[0], 'gb0': mp.conj(g[0]), 'u0': 1 / K[0], 'ub0': 1 / Kb[0]}
    for j in range(NT):
        env['Q%d' % j] = Q[j] * mp.factorial(j)
        env['Qb%d' % j] = mp.conj(Q[j]) * mp.factorial(j)
    return env, dict(K=K, g=g, Q=Q)


def level2_defect(L2, hF):
    """(L2): g' - (hF K - 2 gb Q) on the series, and w0 = 4 Im(Kb g) constant."""
    K, g, Q = L2['K'], L2['g'], L2['Q']
    r = sadd(sder(g), sscale(K, -hF), sscale(smul(sconj(g), Q), 2))
    w = smul(sconj(K), g)
    return max(abs(x) for x in r[:NT - 2]), max(abs(mp.im(x)) for x in w[1:NT - 2]), 4 * mp.im(w[0])


def solve_affine(rows, names, fixed):
    """rows: list of (poly, env). Each poly affine in names (checked). Least squares in real unknowns."""
    eqs = []
    for p, env in rows:
        e = dict(env)
        e.update(fixed)
        base = dict(e)
        for nm in names:
            base[nm] = mp.mpf(0)
        v0 = ev(p, base)
        cols = []
        for nm in names:
            e1 = dict(base)
            e1[nm] = mp.mpf(1)
            cols.append(ev(p, e1) - v0)
        # affinity check at a random combination
        e2 = dict(base)
        lin = v0
        for i, nm in enumerate(names):
            e2[nm] = mp.mpf(i + 2) / 7
            lin += cols[i] * e2[nm]
        assert abs(ev(p, e2) - lin) < mp.mpf(10) ** (-40) * (1 + abs(lin)), 'not affine'
        for part in (mp.re, mp.im):
            row = [part(c) for c in cols]
            if max(abs(x) for x in row) == 0 and abs(part(v0)) < mp.mpf(10) ** -50:
                continue
            eqs.append((row, -part(v0)))
    Am = mp.matrix([r for r, _ in eqs])
    bm = mp.matrix([b for _, b in eqs])
    U, Sv, V = mp.svd_r(Am)                    # least squares by the pseudo-inverse (rank-deficient at Killing data)
    tol = mp.mpf(10) ** -30 * max(Sv)
    x = mp.matrix(Am.cols, 1)
    for i in range(len(Sv)):
        if Sv[i] > tol:
            ui = sum(U[r, i] * bm[r] for r in range(Am.rows)) / Sv[i]
            for j in range(Am.cols):
                x[j] += V[i, j] * ui
    res = Am * x - bm
    scale = max(abs(b) for b in bm) + max(abs(Am[i, j]) for i in range(Am.rows) for j in range(Am.cols))
    # rank (singular values)
    sv = mp.svd_r(Am, compute_uv=False)
    return {nm: x[i] for i, nm in enumerate(names)}, max(abs(r) for r in res) / scale, len(eqs), sv


def run_case(label, kap2_at, tau_at, a_at, om0, hF, s0s):
    log('\n### %s' % label)
    envs = []
    for s0 in s0s:
        env, L2 = jets_from_axis(kap2_at(s0), tau_at(s0), a_at(s0), om0)
        dg, dw, w0 = level2_defect(L2, hF)
        envs.append(env)
        if s0 == s0s[0] or dg > mp.mpf(10) ** -40:
            log('  s0 = %s: level-2 defect |g\' - hF K + 2 gb Q| = %s, |d w0/ds| = %s, w0 = %s' %
                (mp.nstr(s0, 6), mp.nstr(dg, 3), mp.nstr(dw, 3), mp.nstr(w0, 12)))
    fixed3 = {'hF': hF}
    c3, r3, n3, sv3 = solve_affine([(POLYS['C3'], e) for e in envs], ('hFF', 'omF', 'omG'), fixed3)
    log('  level 3: %d real equations, 3 unknowns, singular values %s' % (n3, [mp.nstr(x, 4) for x in sv3]))
    log('           solved hFF = %s, omF = %s, omG = %s' % tuple(mp.nstr(c3[k], 25) for k in ('hFF', 'omF', 'omG')))
    log('           relative residual = %s' % mp.nstr(r3, 3))
    fixed4 = dict(fixed3)
    fixed4.update(c3)
    rows = []
    for e in envs:
        for k in ('w11', 'e03', 'e12'):
            rows.append((POLYS[k], e))
    c4, r4, n4, sv4 = solve_affine(rows, ('hFFF', 'lFF', 'lFG', 'lGG'), fixed4)
    log('  level 4: %d real equations, 4 unknowns, singular values %s' % (n4, [mp.nstr(x, 4) for x in sv4]))
    log('           solved hFFF = %s, lFF = %s, lFG = %s, lGG = %s' %
        tuple(mp.nstr(c4[k], 25) for k in ('hFFF', 'lFF', 'lFG', 'lGG')))
    log('           relative residual = %s' % mp.nstr(r4, 3))
    return r3, r4, c3, c4


def conic(A, s_ratio, N, sign=1):
    n = sign * mp.sqrt(N)
    om = s_ratio * n
    J = (om - n) * A
    e = mp.sqrt(A * A - 1)

    def kap2_at(s0):
        return sadd(sc(A), sscale(cos_series(2 * om, 2 * om * s0), e))

    def tau_at(s0):
        return sadd(sc(J), sscale(sinv(kap2_at(s0)), -om))

    def sigma_at(s0):
        k = ssqrt(kap2_at(s0))
        return sscale(smul(sder(k), sinv(k)), 1 / om)
    return n, om, J, kap2_at, tau_at, sigma_at


A0 = mp.mpf('3.7481243052488845431594708108093524855216698768213')
S0 = mp.mpf('1.0850227682025682316313461367627901927099744213521')
N0 = mp.mpf('1.0497682502201351982314051355478588395388693304764')
n, om, J, k2, ta, sg = conic(A0, S0, N0)
log('vacuum conic: A = %s, om/n = %s, n = %s, om = %s, J = %s' % tuple(mp.nstr(x, 20) for x in (A0, S0, n, om, J)))
period = mp.pi / abs(om)
s0s = [period * (mp.mpf(j) / 9 + mp.mpf(1) / 37) for j in range(9)]

# which level-2 dictionary? test the four sign choices on series at one point
log('\nlevel-2 dictionary search (M126 Thm 3(b)): a = eps1 sigma, om0 = eps2 n, hF = -n^2')
choice = None
for e1 in (1, -1):
    for e2 in (1, -1):
        env, L2 = jets_from_axis(k2(s0s[0]), ta(s0s[0]), sscale(sg(s0s[0]), e1), e2 * n)
        dg, dw, w0 = level2_defect(L2, -n * n)
        log('  a = %+d sigma, om0 = %+d n: |g\' - hF K + 2 gb Q| = %s, w0 = %s' % (e1, e2, mp.nstr(dg, 3), mp.nstr(w0, 8)))
        if dg < mp.mpf(10) ** -40 and choice is None:
            choice = (e1, e2)
assert choice is not None, 'no level-2 dictionary found'
e1, e2 = choice
log('  -> a = %+d sigma, om0 = %+d n, hF = -n^2 satisfies (L2) to working precision' % (e1, e2))

out = run_case('VACUUM CONIC (lane point, 50 digits)', k2, ta, lambda s0: sscale(sg(s0), e1), e2 * n, -n * n, s0s)

# negative control: n perturbed (pp != 0 there)
n2, om2, J2, k2b, tab, sgb = conic(A0, S0 * N0.sqrt() / (N0.sqrt() + mp.mpf('1e-3')), (N0.sqrt() + mp.mpf('1e-3')) ** 2)
log('\n(control) om kept, n -> n + 1e-3, J = (om - n) A: n = %s, om = %s' % (mp.nstr(n2, 12), mp.nstr(om2, 12)))
neg = run_case('NEGATIVE CONTROL', k2b, tab, lambda s0: sscale(sgb(s0), e1), e2 * n2, -n2 * n2, s0s)

# positive control: Killing helix in vacuum. kappa^2 = Kc, sigma = sig0 constant, Riccati (M277 form, I2 = 0):
# 0 = -n sigma^2 - n - n/K^2 - 2 tau/K  =>  tau = -(n K/2)(sigma^2 + 1 + 1/K^2)
Kc, sig0, nk = mp.mpf(13) / 10, mp.mpf(2) / 7, mp.mpf(3) / 5
tauc = -(nk * Kc / 2) * (sig0 ** 2 + 1 + 1 / Kc ** 2)
pos = run_case('POSITIVE CONTROL (Killing helix)', lambda s0: sc(Kc), lambda s0: sc(tauc),
               lambda s0: sc(e1 * sig0), e2 * nk, -nk * nk, s0s[:6])

ok = out[0] < mp.mpf(10) ** -40 and out[1] < mp.mpf(10) ** -40
okneg = neg[0] > mp.mpf(10) ** -8 or neg[1] > mp.mpf(10) ** -8
okpos = pos[0] < mp.mpf(10) ** -40 and pos[1] < mp.mpf(10) ** -40
log('\nRESULT: vacuum conic passes M126 levels <= 4: %s; negative control fails: %s; Killing control passes: %s'
    % (ok, okneg, okpos))
log('time %.1f s' % (time.time() - T0))
sys.exit(0 if (ok and okneg and okpos) else 1)
