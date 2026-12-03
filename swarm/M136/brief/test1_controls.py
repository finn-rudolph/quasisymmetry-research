"""M136 brief writer, first test, part 1: controls of the level-5 W filter (l5w.py).

(a) sanity: L4_W11 vanishes identically along X-orbits (random Fix points, random constants);
(b) positive control: symmetric Killing points (KC1..KC4 = 0) pass, at a large prime;
(c) negative control: the census's helical survivors (reductions of P*) at p = 13, 41, 53 (k = 1 chart) fail;
(d) random Fix points: ranks per truncation (how many conditions the filter adds, per order).
"""
import random, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import l5w, hz
from sympy import sqrt_mod

N = 8
raw = l5w.load_rows()
model = hz.Model()


def sq(p):
    I = int(sqrt_mod(-1, p))
    return min(I, p - I)


def show(tag, st, c, p, I, N=N):
    t0 = time.time()
    rs, A = l5w.run_point(st, c, p, I, N, raw, model)
    w11 = rs['L4_W11'].get(None, [0])
    full = l5w.consistency(rs, p, N)
    sym = l5w.consistency(rs, p, N, ms=('mFFF', 'mFGG'))
    xi, _ = model.run(st, c, 12, p, I)
    print('%s: L4_W11 zero to order %d: %s; X^j Xi_4 (j=1..12) zero: %s' % (
        tag, N, all(v == 0 for v in w11), all(v == 0 for v in xi[1:13])))
    print('   (rank, aug rank) per truncation n=0..%d, 4 unknowns: %s' % (N, full))
    print('   (rank, aug rank) per truncation n=0..%d, symmetric (mFFF, mFGG): %s  [%.1fs]' % (N, sym, time.time() - t0),
          flush=True)
    return full, sym


rng = random.Random(1)
P = 1000037
assert P % 4 == 1
IP = sq(P)

print('== (a), (d): random Fix points mod %d' % P)
for t in range(3):
    g, b, r = (rng.randrange(1, P) for _ in range(3))
    c = [rng.randrange(P) for _ in range(5)]
    show('random %d' % t, hz.fix_state(g, b, r, IP, P), c, P, IP)

print('\n== (b): symmetric Killing points mod %d' % P)


def killing_point(rng, p, I):
    """k = 1: KC1 = hF + gam^2 - 4 bet gam = 0, KC2 = rho + 2 bet gam - 4 bet^2 = 0, KC3 = Q Q'' - Q'^2 = 0 (solve hFF),
    KC4 = J' = 0 (solve lGG); both are affine in the solved constant (checked)."""
    g, b = rng.randrange(1, p), rng.randrange(1, p)
    hF = (4 * b * g - g * g) % p
    r = (4 * b * b - 2 * b * g) % p
    omF, lFF = rng.randrange(p), rng.randrange(p)
    st = hz.fix_state(g, b, r, I, p)

    def d1(c):
        _, A = model.run(st, c, 1, p, I)
        return A[6][1], A[8][1]          # Q'' = Q1', J'
    Q0, Q1 = st[4], st[6]
    kc3 = lambda hFF: (Q0 * d1([hF, hFF, omF, lFF, 0])[0] - Q1 * Q1) % p
    v0, v1, v2 = kc3(0), kc3(1), kc3(2)
    assert (v2 - 2 * v1 + v0) % p == 0, 'KC3 not affine in hFF'
    hFF = (-v0 * pow((v1 - v0) % p, -1, p)) % p
    kc4 = lambda lGG: d1([hF, hFF, omF, lFF, lGG])[1] % p
    w0, w1, w2 = kc4(0), kc4(1), kc4(2)
    assert (w2 - 2 * w1 + w0) % p == 0, 'KC4 not affine in lGG'
    lGG = (-w0 * pow((w1 - w0) % p, -1, p)) % p
    c = [hF, hFF, omF, lFF, lGG]
    assert kc3(hFF) == 0 and kc4(lGG) == 0
    return st, c


for t in range(3):
    st, c = killing_point(rng, P, IP)
    show('Killing %d' % t, st, c, P, IP)

print('\n== (c): helical census survivors (k = 1 chart; M132 census, INBOX)')
for p, pts in ((13, [((4, 4, 9), (2, 2, 6, 1, 8)), ((9, 9, 9), (2, 2, 6, 1, 8))]),
               (41, [((11, 25, 10), (10, 40, 33, 20, 32)), ((18, 26, 39), (17, 10, 3, 5, 4))]),
               (53, [((12, 22, 9), (22, 41, 18, 28, 19)), ((41, 31, 9), (22, 41, 18, 28, 19))])):
    I = sq(p)
    for (g, b, r), c in pts:
        show('p=%d helical (%d,%d,%d) c=%s' % (p, g, b, r, c), hz.fix_state(g, b, r, I, p), list(c), p, I)
