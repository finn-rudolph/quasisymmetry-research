"""Fourth referee of X84 (REVIEW_4): the exceptional ratios f = F/(VL) = -1/3 and 1 on the tie p = 2 delta, 1 < p < 2.
Extends review/c3/B_ftie.py (fork B, REVIEW_3); B_ftie.py itself is unchanged. No lane code imported.

Rows: referee engine review/eng.py; chart: own_lib (REVIEW_2), with the build of review/c2/own_conic.py copied here
so that q may carry weight 2 and extra small symbols (n, mu, w) may be declared.

Chart (N, M, K): t = q^N, x = X q^(-M), D = q^(-K) E. On the tie K = 2M:  L = q^(K-N), A = X q^(K-M),
a = cA/L = c X q^(N-M), F = (4 - o) X^2 q^(2K-2M-N), f = F/(VL) = (4 - o) X^2/V exactly.
At a ratio f0 put V = V0 (1 + mu), V0 = (4 - o) X^2/f0, so f = f0/(1 + mu) exactly.

mode m13 (f0 = -1/3), N, M, K given, q weight 2, n and mu weight 1, P = L (phi + n) with the exact affine rate
  phi = (1 - f)/(16 - L/V) of speed_faces.md.  After z <- W31 every row is q^(4 wL) times a series Rhat(q, n, mu).
  The effective W30 has a unit q-coefficient at n = mu = 0 (the IFT in a of speed_faces.md, here in q since
  a = cX q^(N-M)); solve W30 = 0 for q = q*(n, mu) and print every other row on that graph by weight.
  Claim to test (speed_faces.md, f = -1/3): H41 on the W graph is n^3 (b + O(n, mu)), b != 0.
mode meet (f0 = 1): q weight 1, mu weight 1, w = P/L of weight 0 (exact polynomials in w).  Units symbolic first
  (for the derivative rows DR = E(R) along the actual field, z eliminated), then numeric c, d, X.
  Rows at q = 0 must be b0 C_R, b0 = w (16 (1+mu) w - mu); G_R = (C_W R - C_R W)/q; w <- G_H41 (unit pivot);
  then every G_R on that graph by (q, mu)-degree.
Usage: D_exc.py m13 N M K order [o=<omega_F>] [Kfree] [w4sym]
       D_exc.py meet N M K order [o=<omega_F>] [Kfree] [w4sym]
       (m13 also takes qw=1: q weight 1, for p < 4/3 where s = L dominates a)
"""
import random
import sys
import time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'c2'))
from own_lib import TR, Chart, ROWNAMES, solve_linear, PROFILES  # noqa: E402
from flint import fmpq as Q  # noqa: E402
import sympy as sp  # noqa: E402

T0 = time.time()


def log(*a):
    print(*a, f"[{time.time() - T0:.0f}s]", flush=True)


def build(N, M, K, order, wP, wz, qw, extra, w4sym, xparams=(), reflect=False):
    """own_conic.build (REVIEW_2), profile 'general', with q weight qw and extra small symbols"""
    params = [p for p in PROFILES if p != "omF"] + ["Y", "Y3"] + list(xparams)
    units = ["c", "d", "V", "X", "w4"]
    small = {"q": qw, "P": wP, "z": wz}
    small.update(extra)
    r = TR(units, small, params, order)
    g = r.g
    q, c, d, V, X, P, z = (g[s] for s in ("q", "c", "d", "V", "X", "P", "z"))
    prof = {p: g[p] for p in PROFILES if p != "omF"}
    prof["omF"] = r.red(4 + g["w4"])
    ch = Chart(r, N, M, K, prof)
    lam = r.red(Q(2, N) * (q**K * (c + d) - q**(K - M) * X))
    b, hF = prof["b"], prof["hF"]
    sgn = -1 if reflect else 1  # reflect: the stationary position is d (own_conic.build, REVIEW_2)
    EX = r.red(M * lam * X + q**(M + K) * hF - q**(K - M) * X**2 + 2 * b * q**(M + K + N) * sgn * (c - d)
               - b**2 * q**(M + K + 2 * N))
    ch.put("q", q * lam)
    ch.put("c", P)
    ch.put("d", V)
    ch.put("X", EX)
    ch.put("P", K * lam * P + z)
    ch.put("V", K * lam * V + g["Y"])
    ch.put("z", 2 * K * lam * z + g["Y3"])
    ch.build_jets(*((d, c) if reflect else (c, d)), lam, kmax=3)
    Y0, a0 = solve_linear(r, ch.row("C3"), "Y")
    log("C3 pivot on q^(2K) D^2 d:", a0)
    ch.put("V", r.subs(ch.field["V"], {"Y": Y0}))
    ch.build_jets(*((d, c) if reflect else (c, d)), lam, kmax=3)
    Y3, a3 = solve_linear(r, ch.row("W11"), "Y3")
    log("W11 pivot on q^(3K) D^3 c:", a3)
    ch.put("z", r.subs(ch.field["z"], {"Y3": Y3}))
    ch.build_jets(*((d, c) if reflect else (c, d)), lam, kmax=6)
    assert ch.row("C3") == 0 and ch.row("W11") == 0
    return r, ch, lam


def profile_values(opts):
    """numeric profiles (fork B's sample); omega_F from o=, K0 = 0 unless Kfree; w4 kept symbolic with w4sym"""
    W4N = next((Q(a[2:]) - 4 for a in opts if a.startswith('o=')), Q(-7, 2))
    seed = next((int(a[5:]) for a in opts if a.startswith('seed=')), 51220261)
    rnd = random.Random(seed)
    num = {n: Q(rnd.randint(1, 40), rnd.randint(1, 40)) * rnd.choice((1, -1))
           for n in ('b', 'hF', 'hFF', 'hFFF', 'hFFFF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG')}
    return W4N, num


def series_inv_1pm(r, mu, order):
    """1/(1 + mu) truncated"""
    out, t = r.one, r.one
    for _ in range(order + 1):
        t = r.red(-t * mu)
        if t == 0:
            break
        out += t
    return r.red(out)


def by_weight(r, f, wmax):
    """weighted-homogeneous parts of f up to wmax, as sympy expressions"""
    out = {}
    for k in range(0, wmax + 1):
        p = r.part(f, k)
        if p != 0:
            out[k] = sp.factor(to_sympy(r, p))
    return out


def to_sympy(r, f):
    sy = {n: sp.Symbol(n) for n in r.names}
    for u in r.units:
        sy['i' + u] = 1 / sy[u]
    return sum((sp.Rational(int(c.p), int(c.q)) * sp.Mul(*[sy[n]**k for n, k in zip(r.names, e) if k])
                for e, c in f.terms()), sp.Integer(0))


def numeric_units(r, opts, W4N, num, w4sym, V0expr=None):
    """substitution dict: numeric profiles, w4 (unless w4sym), and c, d, X (fork B's point)"""
    sub = {k: r.ctx.constant(v) for k, v in num.items()}
    if not w4sym:
        sub['w4'] = r.ctx.constant(W4N)
        sub['iw4'] = r.ctx.constant(1 / W4N)
    if 'Kfree' not in opts:  # K0 = 2 lFG + omF omG = 0
        sub['lFG'] = r.red(-(4 + (r.g['w4'] if w4sym else r.ctx.constant(W4N))) * num['omG'] / 2)
        num = dict(num, lFG='-(4 + w4) omG/2' if w4sym else -(4 + W4N) * num['omG'] / 2)
    else:
        log('K0 = 2 lFG + omF omG =', 'symbolic in w4' if w4sym else 2 * num['lFG'] + (4 + W4N) * num['omG'])
    pt = {'c': Q(3, 7), 'd': Q(-5, 4), 'X': Q(2, 3)}
    if 'pt2' in opts:  # a second point
        pt = {'c': Q(-11, 5), 'd': Q(2, 9), 'X': Q(-7, 4)}
    for k, v in pt.items():
        sub[k] = r.ctx.constant(v)
        sub['i' + k] = r.ctx.constant(1 / v)
    return sub, pt, num


def solve_z(r, rows):
    f = rows['W31']
    origin = {k: r.zero for k in r.small if k != 'z'}
    piv = r.part(r.subs(f.derivative('z'), dict(origin, z=r.zero)), 0)
    ipiv = r.inv_monomial(piv)
    Z = r.zero
    for _ in range(4 * r.order + 4):
        res = r.subs(f, {'z': Z})
        if res == 0:
            break
        Z = r.red(Z - r.low(res)[1] * ipiv)
    assert r.subs(f, {'z': Z}) == 0
    log('W31 z pivot', piv)
    return Z


def divide_q(r, f, k=None):
    """f / q^k (k = least q-power if None), asserting divisibility; returns (quotient, k)"""
    iq = r.names.index('q')
    if k is None:
        k = min(e[iq] for e, c in f.terms())
    d = {}
    for e, c in f.terms():
        assert e[iq] >= k, ('not divisible by q^%d' % k, e)
        m = list(e)
        m[iq] -= k
        d[tuple(m)] = c
    return r.ctx.from_dict(d), k


# --------------------------------------------------------------------------------------------- f0 = -1/3
def mode_m13(N, M, K, order, opts):
    assert K == 2 * M and N < K < 2 * N
    f0 = Q(-1, 3)
    w4sym = 'w4sym' in opts
    W4N, num = profile_values(opts)
    wL = K - N  # L = q^wL
    qw = next((int(a[3:]) for a in opts if a.startswith('qw=')), 2)
    r, ch, lam = build(N, M, K, order, qw * wL, 2 * qw * wL, qw, {'n': 1, 'mu': 1}, w4sym,
                       reflect='reflect' in opts)
    if 'reflect' in opts:
        log('reflected orientation: stationary position d (W-odd rows change sign)')
    g = r.g
    q, n, mu = g['q'], g['n'], g['mu']
    log(f'chart N={N} M={M} K={K}: p={sp.Rational(K, N)}, m={sp.Rational(M, N)}, L=q^{wL}, a=cXq^{N - M};'
        f' q weight {qw}, n, mu weight 1; order {order}')
    sub, pt, num = numeric_units(r, opts, W4N, num, w4sym)
    w4 = g['w4'] if w4sym else r.ctx.constant(W4N)
    log('omega_F', 'symbolic' if w4sym else 4 + W4N, 'K0',
        'free' if 'Kfree' in opts else 0, 'profiles', {k: str(v) for k, v in num.items()}, 'c, d, X', pt)
    rows = {k: r.red(r.subs(ch.row(k), sub)) for k in ROWNAMES if k not in ('C3', 'W11')}
    # V = V0 (1 + mu), V0 = (4 - o) X^2/f0 = -w4 X^2/f0
    Xn = r.ctx.constant(pt['X'])
    V0 = r.red(-w4 * Xn**2 / f0)
    iV0 = r.red(-(g['iw4'] if w4sym else r.ctx.constant(1 / W4N)) / Xn**2 * f0)
    inv1 = series_inv_1pm(r, mu, order)
    Vs = r.red(V0 * (1 + mu))
    iVs = r.red(iV0 * inv1)
    rows = {k: r.subs(v, {'V': Vs, 'iV': iVs}) for k, v in rows.items()}
    Z = solve_z(r, rows)
    rows = {k: r.subs(v, {'z': Z}) for k, v in rows.items() if k != 'W31'}
    # exact affine rate phi = (1 - f)/(16 - L/V), f = f0/(1 + mu), L = q^wL
    L = q**wL
    one_m_f = r.red(1 - f0 * inv1)
    geo, t = r.one, r.one
    for _ in range(order + 1):
        t = r.red(t * L * iVs / 16)
        if t == 0:
            break
        geo += t
    phi = r.red(one_m_f * geo / 16)
    log('phi through weight 4:', by_weight(r, phi, 4))
    P = r.red(L * (phi + n))
    hat, tops = {}, {}
    for k, v in rows.items():
        v = r.subs(v, {'P': P})
        if v == 0:
            log(k, 'zero through weight', order)
            continue
        hat[k], e = divide_q(r, v)
        tops[k] = order - qw * e
    log('rows divided by their least q-power; known through weight', tops)
    top = min(tops.values())
    W = hat['W30']
    at0 = r.subs(W, {'q': r.zero})
    log('W at q = 0 (a = s = 0) by weight:', by_weight(r, at0, min(top, 3)))
    # Weierstrass normal form modulo W: W(q, 0, 0) = alpha q^e0 + ..., alpha a number (e0 = N - M: the a-term)
    W00 = r.subs(W, {'n': r.zero, 'mu': r.zero})
    e0 = min(e[r.names.index('q')] for e, c in W00.terms())
    log('W at n = mu = 0: least q-power', e0, '(a = cX q^%d)' % (N - M), 'coefficient',
        to_sympy(r, r.coeff(W00, 'q', e0)))
    assert e0 == N - M
    iq = r.names.index('q')
    hiW = r.ctx.from_dict({e: c for e, c in W.terms() if e[iq] >= e0})
    loW = r.red(W - hiW)
    U, _ = divide_q(r, hiW, e0)
    U0 = r.part(U, 0)
    iU0 = r.inv_monomial(U0)
    h = r.red((U - U0) * iU0)
    iU, t = r.one, r.one
    for _ in range(order + 2):
        t = r.red(-t * h)
        if t == 0:
            break
        iU += t
    iU = r.red(iU * iU0)
    Rq = r.red(-loW * iU)  # q^e0 = Rq on W = 0
    log('on W = 0: q^%d =' % e0, by_weight(r, Rq, min(top, 3)))

    def nf(f):
        for _ in range(8 * order + 8):
            hi = r.ctx.from_dict({e: c for e, c in f.terms() if e[iq] >= e0})
            if hi == 0:
                return f
            qq, _ = divide_q(r, hi, e0)
            f = r.red(f - hi + qq * Rq)
        raise RuntimeError('normal form did not terminate')
    assert nf(W) == 0
    cX = pt['c'] * pt['X']
    out = {}
    for k, v in hat.items():
        if k == 'W30':
            continue
        lin = r.part(r.coeff(r.subs(v, {'n': r.zero, 'mu': r.zero}), 'q', e0), 0)
        on = nf(v)
        parts = by_weight(r, on, min(tops[k], tops['W30']))  # the reduction is known through W's weight only
        out[k] = (lin, parts)
        log(k, ': a-coefficient ([q^%d] / cX) at n = mu = 0:' % e0, sp.factor(to_sympy(r, lin) / sp.Rational(cX.p, cX.q)))
        log(k, 'normal form on W = 0 by weight:', parts if len(str(parts)) < 3000 else {w: '...' for w in parts})
    nn = sp.Symbol('n')
    for k, (lin, parts) in out.items():
        if parts:
            la = to_sympy(r, lin) / sp.Rational(cX.p, cX.q)
            low = min(parts)
            cl = sp.Poly(parts[low], nn).coeff_monomial(nn**low)
            ok = all(sp.Poly(sp.expand(v), nn).as_expr().subs(nn, 0) == 0 and
                     min(m[0] for m in sp.Poly(sp.expand(v), nn).monoms()) >= low for v in parts.values())
            if la != 0:
                log(k, 'lowest weight %d; every printed term divisible by n^%d: %s; ratio [n^%d] / a-coefficient:'
                    % (low, low, ok, low), sp.factor(cl / la))
    log('lane (exceptional_affine.txt, meet_forms.txt): B = dH41: [n^3] 8/7, a-column -7/864, ratio',
        sp.Rational(8, 7) / sp.Rational(-7, 864), '; DB... not rows here; H: [n^2] 16/63, a-column 2(18K+1)/81')
    log('complete')


def main():
    mode = sys.argv[1]
    if mode == 'm13':
        N, M, K, order = (int(a) for a in sys.argv[2:6])
        mode_m13(N, M, K, order, sys.argv[6:])
    elif mode == 'meet':
        N, M, K, order = (int(a) for a in sys.argv[2:6])
        mode_meet(N, M, K, order, sys.argv[6:])
    else:
        raise SystemExit('unknown mode')


def mode_meet(N, M, K, order, opts):
    """f0 = 1: the two base rates w = 0 and w = phi meet; the lane's division by the base pair, in the own engine"""
    assert K == 2 * M and N < K < 2 * N
    w4sym = 'w4sym' in opts
    W4N, num = profile_values(opts)
    wL = K - N
    r, ch, lam = build(N, M, K, order, wL, 2 * wL, 1, {'mu': 1}, w4sym, xparams=('w',), reflect='reflect' in opts)
    if 'reflect' in opts:
        log('reflected orientation: stationary position d (W-odd rows change sign)')
    g = r.g
    q, mu, w = g['q'], g['mu'], g['w']
    log(f'chart N={N} M={M} K={K}: p={sp.Rational(K, N)}, m={sp.Rational(M, N)}, L=q^{wL}, a=cXq^{N - M};'
        f' q, mu weight 1, w = P/L weight 0; order {order}')
    sub, pt, num = numeric_units(r, opts, W4N, num, w4sym)
    unitsub = {k: v for k, v in sub.items() if k in ('c', 'ic', 'd', 'id', 'X', 'iX')}
    profsub = {k: v for k, v in sub.items() if k not in unitsub}
    log('omega_F', 'symbolic' if w4sym else 4 + W4N, 'K0',
        'free' if 'Kfree' in opts else 0, 'profiles', {k: str(v) for k, v in num.items()}, 'c, d, X', pt)
    ch.field = {k: r.red(r.subs(v, profsub)) for k, v in ch.field.items()}
    names = ['W30', 'W31', 'H30', 'H40', 'H41', 'H42', 'H43', 'H44']
    rows = {k: r.red(r.subs(ch.row(k), profsub)) for k in names}
    Z = solve_z(r, rows)
    rows = {k: r.subs(v, {'z': Z}) for k, v in rows.items() if k != 'W31'}
    field = {k: r.subs(v, {'z': Z}) for k, v in ch.field.items() if k != 'z'}

    def E(y):
        out = r.zero
        for k, v in field.items():
            if v != 0:
                dy = y.derivative(k)
                if dy != 0:
                    out += r.red(dy * v)
        return r.red(out)
    # the lane's normalization (angular_system.py): B = d H41, B2 = d H42, W = W30, H = H30; DR = E(R)
    for k, fac in (('W30', r.one), ('H41', g['d']), ('H42', g['d']), ('H30', r.one)):
        rows['D' + k] = E(r.red(fac * rows[k]))
    log('derivative rows E(W30), E(d H41), E(d H42), E(H30) along the actual field (z eliminated)')
    # numeric c, d, X; V = V0 (1 + mu), V0 = -w4 X^2 (f0 = 1)
    Xn = r.ctx.constant(pt['X'])
    w4 = g['w4'] if w4sym else r.ctx.constant(W4N)
    iw4 = g['iw4'] if w4sym else r.ctx.constant(1 / W4N)
    inv1 = series_inv_1pm(r, mu, order)
    Vs = r.red(-w4 * Xn**2 * (1 + mu))
    iVs = r.red(-iw4 / Xn**2 * inv1)
    P = r.red(q**wL * w)
    hat, tops = {}, {}
    for k, v in rows.items():
        v = r.subs(v, unitsub)
        v = r.subs(v, {'V': Vs, 'iV': iVs})
        v = r.subs(v, {'P': P})
        if v == 0:
            log(k, 'zero through weight', order)
            continue
        hat[k], e = divide_q(r, v)
        tops[k] = order - e
    log('rows divided by their least q-power; known through (q, mu)-degree', tops)
    # rows at q = 0 must be b0 C_R, b0 = w (16 (1 + mu) w - mu)
    Dlin = r.red(16 * (1 + mu) * w - mu)
    lead_inv = r.red(inv1 / 16)
    iw = r.names.index('w')

    def div_b0(f, deg_known):
        assert r.coeff(f, 'w', 0) == 0, 'not divisible by w'
        f1 = r.ctx.from_dict({tuple(x - (1 if i == iw else 0) for i, x in enumerate(e)): c for e, c in f.terms()})
        deg = max((e[iw] for e, c in f1.terms()), default=0)
        C = r.zero
        rem = f1
        for k in range(deg, 0, -1):
            t = r.red(r.coeff(rem, 'w', k) * lead_inv)
            C = r.red(C + t * w**(k - 1))
            rem = r.red(rem - t * w**(k - 1) * Dlin)
        bad = by_weight(r, rem, deg_known)
        assert not bad, ('not divisible by the affine factor', bad)
        return r.ctx.from_dict({e: c for e, c in C.terms() if r.weight(e) <= deg_known})
    C = {k: div_b0(r.subs(v, {'q': r.zero}), tops[k]) for k, v in hat.items()}
    log('every row and derivative row at q = 0 is b0 C_R, b0 = w (16(1+mu) w - mu): checked')
    log('C_W at w = mu = 0:', to_sympy(r, r.subs(C['W30'], {'w': r.zero, 'mu': r.zero})))
    G = {}
    for k, v in hat.items():
        if k == 'W30':
            continue
        kd = min(tops[k], tops['W30'])
        x = r.red(C['W30'] * v - C[k] * hat['W30'], kd)
        G[k], e = divide_q(r, x, 1)
        tops['G' + k] = kd - 1
    origin = {'q': r.zero, 'w': r.zero, 'mu': r.zero}
    log('G_R = (C_W R - C_R W)/q at the meeting point:', {k: to_sympy(r, r.subs(v, origin)) for k, v in G.items()})
    GB = G['H41']
    piv = r.part(r.subs(GB.derivative('w'), origin), 0)
    log('G_H41 w-pivot:', to_sympy(r, piv), '; C_W', to_sympy(r, r.subs(C['W30'], origin)))
    ipiv = r.inv_monomial(piv)
    wg = r.zero
    for _ in range(4 * order + 4):
        res = r.subs(GB, {'w': wg})
        if res == 0:
            break
        wg = r.red(wg - r.low(res)[1] * ipiv)
    assert r.subs(GB, {'w': wg}) == 0
    log('G_H41 graph w(q, mu) by degree:', by_weight(r, wg, min(tops['GH41'], 3)))
    log('   affine rate at q = 0 for comparison: mu/(16(1+mu)) =', by_weight(r, r.red(mu * inv1 / 16), 3))
    log('W on the graph:', by_weight(r, r.subs(hat['W30'], {'w': wg}), min(tops['W30'], 4)))
    log('H30 itself on the graph:', by_weight(r, r.subs(hat['H30'], {'w': wg}), min(tops['H30'], tops['GH41'] + 1, 4)))
    for k, v in G.items():
        on = r.subs(v, {'w': wg})
        log('G_' + k, 'on the graph by (q, mu)-degree:', by_weight(r, on, min(tops['G' + k], tops['GH41'])))
    log('lane (meet_forms.txt, meet_certificate.txt), K = 0: second coefficients DW -7(8o-29)/768,'
        ' DB -(3280o-10213)/18432, DB2 (2608o-7777)/18432, H 8(10o-37)/9; G_H constant -K/12; C_W 1/16, pivot -9/128')
    log('complete')


if __name__ == '__main__':
    main()
