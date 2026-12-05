"""M132 referee, addendum 4 (5 Dec): M136's level-5 W filter (swarm/M136/brief/l5w.py) on the twisted-chart census
survivors, as M136 result.md ("Unfinished runs") prescribes: state and constants of census_slice.py's --twist branch,
then l5w.consistency(rs, p, N, ms=('mFFF', 'mFGG'), rows=('L5_W12',)); a non-Killing point fails level 5 iff the
augmented rank exceeds the rank at some truncation.

Before using the filter in the twisted chart, two checks that the twisted state is legitimate input for it:
(A) covariance: at primes p = 1 mod 8 (nu = 2 is a square, s^2 = 2), the twisted state of (g, b, rho, c) must behave
    exactly like the k = 1 Fix state of (s g, s b, rho, c): the same rank profile of the W filter, X^j Xi_4 = 0 at the
    same j, and the Hurwitz values related by a geometric factor a l^j (rotation + dilation; odd orders vanish on Fix). Random points, Killing
    points and a non-Killing point of the level-4 set (P*'s reduction) are tested.
(B) positive control in the twisted chart at p = 53 and 61 (nu = 2 a non-square): Killing points built in the twisted
    chart (KC1, KC2 by formula, KC3, KC4 solved affinely in hFF, lGG) must have X^j Xi_4 = 0 (j <= 30) and pass.
Then (C) the survivors: C53t's two (and, as a second instance, the two of the p = 13 twisted census)."""
import random, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'swarm/M136/brief'))
import l5w, hz  # noqa: E402
from sympy import sqrt_mod, isprime  # noqa: E402

N = 8
raw = l5w.load_rows()
model = hz.Model()
SYMR = dict(ms=('mFFF', 'mFGG'), rows=('L5_W12',))           # M136's prescription
SYM2 = dict(ms=('mFFF', 'mFGG'))                              # both mixed rows
allok = True


def sq(p):
    I = int(sqrt_mod(-1, p))
    return min(I, p - I)


def least_nonsq(p):
    return next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)


def twisted(g, b, r, c, p, I, nu):
    """census_slice.py, --twist branch (lines 430-433), verbatim."""
    st = [1, nu, nu * I * g % p, -nu * nu * I * g % p, I * b % p, -nu * nu * I * b % p, r % p, nu * nu * r % p, 0]
    return st, [nu * c[0] % p, nu * c[1] % p, c[2], c[3], c[4] * pow(nu, -1, p) % p]


def profile(st, c, p, I):
    rs, A = l5w.run_point(st, c, p, I, N, raw, model)
    xi, _ = model.run(st, c, 30, p, I)
    w11 = all(v == 0 for v in rs['L4_W11'].get(None, [0]))
    return dict(xi=xi, w11=w11, r1=l5w.consistency(rs, p, N, **SYMR), r2=l5w.consistency(rs, p, N, **SYM2),
                r4=l5w.consistency(rs, p, N))


def fails(prof):
    return any(ra > rk for rk, ra in prof)


def geometric(x, y, p):
    """is x_j = a l^j y_j for all j (with x_j = 0 iff y_j = 0)?"""
    if any((u == 0) != (v == 0) for u, v in zip(x, y)):
        return False
    js = [j for j in range(len(x)) if y[j]]
    if len(js) < 3:
        return 'n/a'                      # Xi_4 zero along the orbit: nothing to compare
    rr = {j: x[j] * pow(y[j], -1, p) % p for j in js}
    j0, j1 = js[0], js[1]                 # on Fix the odd orders vanish (symmetry): steps of d = 2
    d = j1 - j0
    if any((j - j0) % d for j in js):
        return False
    L = rr[j1] * pow(rr[j0], -1, p) % p   # = l^d
    return all(rr[j] == rr[j0] * pow(L, (j - j0) // d, p) % p for j in js)


def killing_twisted(rng, p, I, nu):
    """a Killing point in the twisted chart: Fix point gam = sqrt(nu) g, bet = sqrt(nu) b; KC1, KC2 (k = 1 formulas
    in gam, bet) give hF = nu (4 b g - g^2), rho = nu (4 b^2 - 2 b g); KC3 = Q Q'' - Q'^2 = 0 and KC4 = J' = 0 are
    solved affinely for the twisted constants hFF~ = nu hFF and lGG~ = lGG/nu in the twisted state."""
    g, b = rng.randrange(1, p), rng.randrange(1, p)
    hF = nu * (4 * b * g - g * g) % p
    r = nu * (4 * b * b - 2 * b * g) % p
    omF, lFF = rng.randrange(p), rng.randrange(p)
    st, _ = twisted(g, b, r, [0] * 5, p, I, nu)

    def d1(ct):
        _, A = model.run(st, ct, 1, p, I)
        return A[6][1], A[8][1]
    Q0, Q1 = st[4], st[6]
    kc3 = lambda x: (Q0 * d1([nu * hF % p, x, omF, lFF, 0])[0] - Q1 * Q1) % p
    v0, v1, v2 = kc3(0), kc3(1), kc3(2)
    assert (v2 - 2 * v1 + v0) % p == 0 and (v1 - v0) % p
    hFFt = (-v0 * pow((v1 - v0) % p, -1, p)) % p
    kc4 = lambda x: d1([nu * hF % p, hFFt, omF, lFF, x])[1] % p
    w0, w1, w2 = kc4(0), kc4(1), kc4(2)
    assert (w2 - 2 * w1 + w0) % p == 0 and (w1 - w0) % p
    lGGt = (-w0 * pow((w1 - w0) % p, -1, p)) % p
    return st, [nu * hF % p, hFFt, omF, lFF, lGGt], (g, b, r)


def show(tag, pr):
    print('  %s: L4_W11 = 0: %s; X^j Xi_4 = 0 for j = 1..30: %s' % (tag, pr['w11'], all(v == 0 for v in pr['xi'][1:])))
    print('     (rank, aug) n = 0..%d, symmetric, L5_W12 (M136): %s -> %s' % (N, pr['r1'], 'FAILS level 5' if fails(pr['r1']) else 'passes'))
    print('     symmetric, L5_W12 + L5_W21: %s; 4 unknowns, both rows: %s' % (pr['r2'][-1], pr['r4'][-1]))


# ---- (A) covariance at p = 1 mod 8 (nu = 2 a square)
print('== (A) the twisted state against the k = 1 state, nu = 2 a square')
rng = random.Random(5)
for p in [q for q in range(1000001, 1000400, 8) if isprime(q)][:2] + [17, 41]:
    assert p % 8 == 1 and isprime(p)
    I = sq(p)
    s0 = int(sqrt_mod(2, p))
    pts = []
    for t in range(3):
        pts.append(('random', rng.randrange(1, p), rng.randrange(1, p), rng.randrange(p), [rng.randrange(p) for _ in range(5)]))
    # Killing points of the k = 1 chart written as (g, b) = (gam, bet)/s
    for t in range(2):
        gam, bet = rng.randrange(1, p), rng.randrange(1, p)
        hF = (4 * bet * gam - gam * gam) % p
        rho = (4 * bet * bet - 2 * bet * gam) % p
        omF, lFF = rng.randrange(p), rng.randrange(p)
        stk = hz.fix_state(gam, bet, rho, I, p)

        def d1(c, stk=stk):
            _, A = model.run(stk, c, 1, p, I)
            return A[6][1], A[8][1]
        kc3 = lambda x: (stk[4] * d1([hF, x, omF, lFF, 0])[0] - stk[6] ** 2) % p
        v0, v1 = kc3(0), kc3(1)
        hFF = (-v0 * pow((v1 - v0) % p, -1, p)) % p
        kc4 = lambda x: d1([hF, hFF, omF, lFF, x])[1] % p
        w0, w1 = kc4(0), kc4(1)
        lGG = (-w0 * pow((w1 - w0) % p, -1, p)) % p
        si = pow(s0, -1, p)
        pts.append(('Killing', gam * si % p, bet * si % p, rho, [hF, hFF, omF, lFF, lGG]))
    if p == 41:   # P*'s reductions at 41 (k = 1 census survivors), written as (g, b) = (gam, bet)/s
        si = pow(s0, -1, p)
        for (gam, bet, rho), c in (((11, 25, 10), [10, 40, 33, 20, 32]), ((18, 26, 39), [17, 10, 3, 5, 4])):
            pts.append(('P* mod 41', gam * si % p, bet * si % p, rho, c))
    for kind, g, b, r, c in pts:
        res = []
        for s in (s0, p - s0):
            pk = profile(hz.fix_state(s * g % p, s * b % p, r, I, p), c, p, I)
            st, ct = twisted(g, b, r, c, p, I, 2)
            pt = profile(st, ct, p, I)
            same = (pk['r1'] == pt['r1'] and pk['r2'] == pt['r2'] and pk['r4'] == pt['r4']
                    and [v == 0 for v in pk['xi']] == [v == 0 for v in pt['xi']] and pk['w11'] and pt['w11'])
            geo = geometric(pt['xi'], pk['xi'], p)
            res.append((same, geo, pt['r1'][-1], fails(pt['r1']), all(v == 0 for v in pt['xi'][1:])))
        ok = any(x[0] for x in res)
        allok &= ok
        if kind == 'Killing':
            allok &= all(not x[3] and x[4] for x in res if x[0])
        if kind.startswith('P*'):
            allok &= all(x[3] and x[4] for x in res if x[0])
        print('  p = %d %-9s (g, b, rho) = (%d, %d, %d): s = +sqrt 2: profiles equal %s, Xi geometric %s; '
              's = -sqrt 2: equal %s, geometric %s | twisted: last (rank, aug) %s, fails level 5 %s, Xi_4 orbit zero %s'
              % (p, kind, g, b, r, res[0][0], res[0][1], res[1][0], res[1][1], res[0][2], res[0][3], res[0][4]))

# ---- (B) positive control in the twisted chart, nu a non-square
print('\n== (B) Killing points built in the twisted chart (nu the least non-square)')
for p in (13, 53, 61):
    I, nu = sq(p), least_nonsq(p)
    rng = random.Random(p)
    for t in range(4):
        st, ct, gbr = killing_twisted(rng, p, I, nu)
        pr = profile(st, ct, p, I)
        ok = pr['w11'] and all(v == 0 for v in pr['xi'][1:]) and not fails(pr['r1']) and not fails(pr['r2'])
        allok &= ok
        print('  p = %d nu = %d Killing (g, b, rho) = %s, c~ = %s: Xi_4 orbit zero %s, L4_W11 = 0 %s, passes W filter '
              '(%s; both rows %s): %s' % (p, nu, gbr, ct, all(v == 0 for v in pr['xi'][1:]), pr['w11'], pr['r1'][-1],
                                          pr['r2'][-1], ok))
    # negative: a random twisted point is not in V(30) and must fail the filter generically
    g, b, r, c = rng.randrange(1, p), rng.randrange(1, p), rng.randrange(p), [rng.randrange(p) for _ in range(5)]
    st, ct = twisted(g, b, r, c, p, I, nu)
    pr = profile(st, ct, p, I)
    print('  p = %d random twisted point: Xi_4 orbit zero %s, W filter last (rank, aug) %s' % (p, all(v == 0 for v in pr['xi'][1:]), pr['r1'][-1]))

# ---- (C) the twisted census survivors
print('\n== (C) the survivors of the twisted censuses (merged logs)')
SURV = [(53, (9, 43, 1), [33, 35, 2, 43, 4], 'rounds/R15/cluster_out/M132_C53t/C53t_31463542.txt'),
        (53, (44, 10, 1), [33, 35, 2, 43, 4], 'rounds/R15/cluster_out/M132_C53t/C53t_31463542.txt'),
        (13, (1, 1, 5), [8, 0, 10, 4, 10], 'swarm/M132/review/census/merge_p13.txt'),
        (13, (12, 12, 5), [8, 0, 10, 4, 10], 'swarm/M132/review/census/merge_p13.txt')]
for p, (g, b, r), c, f in SURV:
    I, nu = sq(p), least_nonsq(p)
    t0 = time.time()
    st, ct = twisted(g, b, r, c, p, I, nu)
    pr = profile(st, ct, p, I)
    ok = pr['w11'] and all(v == 0 for v in pr['xi'][1:]) and fails(pr['r1'])
    allok &= ok
    show('p = %d (g, b, rho) = (%d, %d, %d), c = %s [%s] (%.1f s)' % (p, g, b, r, c, f.split('/')[-1], time.time() - t0), pr)
print('\nall checks as expected (covariance, twisted Killing controls pass, every twisted survivor fails level 5):', allok)
sys.exit(0 if allok else 3)
