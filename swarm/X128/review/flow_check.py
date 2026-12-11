"""Method-independent spot check of the alphabet rows (referee).

Build exact truncated power series in an auxiliary parameter s that satisfy the chart relations
used by the lane's alphabet: t' = -l0 t, x' = hF - x^2 - dl t z/2, l_{j+1} = -2 l_j'/l0, p likewise,
with l0(s), p0(s) random polynomials.  Then u = c'/c - sigma, v = d'/d + sigma, r_{j+1} = r_j' + u r_j,
s_{j+1} = s_j' + v s_j are computed by series differentiation (no twisted recurrence), and the source
rows (field.txt, rows_jet.txt) are evaluated at s = 0.  They must equal the lane's alphabet polynomials
at the point (t(0), x(0), x1 = -2 x'(0)/l0(0), l_j(0), p_j(0)).
"""
import random, sys, time
from fractions import Fraction as Fr
from pathlib import Path
from flint import fmpq

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tables import CONSTS, SRCVARS
from rows_indep import source_rows, decode_lane, ALPH, NJ

N = 9   # series length (orders 0..8); five derivatives are needed


def mul(a, b):
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(N)]


def inv(a):
    assert a[0] != 0
    out = [Fr(0)] * N
    out[0] = 1 / a[0]
    for k in range(1, N):
        out[k] = -sum(a[i] * out[k - i] for i in range(1, k + 1)) / a[0]
    return out


def der(a):
    return [a[k + 1] * (k + 1) for k in range(N - 1)] + [Fr(0)]


def integ(a, c0):
    return [c0] + [a[k - 1] / k for k in range(1, N)]


def add(*xs):
    return [sum(v) for v in zip(*xs)]


def sc(c, a):
    return [c * v for v in a]


def const(c):
    return [Fr(c)] + [Fr(0)] * (N - 1)


def run(chart, rng):
    kv = {k: Fr(rng.randint(-9, 9) or 1, rng.randint(1, 5)) for k in CONSTS}
    dl, h = kv['dl'], kv['hF']
    l0 = [Fr(rng.randint(-9, 9), rng.randint(1, 4)) for _ in range(N)]
    l0[0] = Fr(rng.choice([-3, -2, -1, 1, 2, 3]), rng.randint(1, 3))
    p0 = [Fr(rng.randint(-9, 9), rng.randint(1, 4)) for _ in range(N)]
    p0[0] = Fr(rng.choice([-3, -2, -1, 1, 2, 3]), rng.randint(1, 3))
    t0, x0 = Fr(rng.randint(1, 9), rng.randint(1, 4)), Fr(rng.randint(-9, 9), rng.randint(1, 4))
    # t' = -l0 t, solved by Picard iteration
    t = const(t0)
    for _ in range(N + 1):
        t = integ(sc(-1, mul(l0, t)), t0)

    def chart_cd(x):
        s_ = add(x, sc(Fr(-1, 2), l0))
        if chart == 'Z':
            c = add(sc(Fr(1, 2), s_), sc(Fr(1, 4), p0), sc(-dl / 8, t))
            d = add(s_, sc(-1, c))
        elif chart == 'C':
            c = p0; d = add(s_, sc(-1, p0))
        else:
            d = p0; c = add(s_, sc(-1, p0))
        return c, d
    x = const(x0)
    for _ in range(N + 1):
        c, d = chart_cd(x)
        z = add(sc(2, add(c, sc(-1, d))), sc(dl / 2, t))
        rhs = add(const(h), sc(-1, mul(x, x)), sc(-dl / 2, mul(t, z)))
        x = integ(rhs, x0)
    c, d = chart_cd(x)
    z = add(sc(2, add(c, sc(-1, d))), sc(dl / 2, t))
    sigma = add(sc(dl, t), sc(2, add(c, sc(-1, d))))
    if chart == 'Z':
        assert z == p0
    il0 = inv(l0)
    ls, ps = [l0], [p0]
    for j in range(NJ):
        ls.append(sc(-2, mul(der(ls[-1]), il0)))
        ps.append(sc(-2, mul(der(ps[-1]), il0)))
    u = add(mul(der(c), inv(c)), sc(-1, sigma))
    v = add(mul(der(d), inv(d)), sigma)
    r, s = {1: u}, {1: v}
    for j in range(1, 5):
        r[j + 1] = add(der(r[j]), mul(u, r[j]))
        s[j + 1] = add(der(s[j]), mul(v, s[j]))
    a = add(x, sc(-dl / 2, t))
    e = sc(Fr(1, 2), add(r[2], sc(-1, s[2])))
    # sanity: the chart identity Du = A + e - u^2 is not used; e is defined by r2 - s2
    val = {'t': t[0], 'ti': 1 / t[0], 'c': c[0], 'ci': 1 / c[0], 'd': d[0], 'di': 1 / d[0], 'a': a[0],
           'u': u[0], 'v': v[0], 'e': e[0], 'r6': Fr(0), 's6': Fr(0)}
    for j in range(2, 6):
        val['r%d' % j] = r[j][0]
        val['s%d' % j] = s[j][0]
    val.update(kv)
    src = source_rows()
    pt = [fmpq(val[n].numerator, val[n].denominator) for n in SRCVARS]
    expect = {name: f(*pt) for name, f in src.items()}
    # S: x' = -(l0/2) x1 by definition of x1 = theta x; S = -l0 x1/2 - slope = x' - slope at the point
    x1 = -2 * der(x)[0] / l0[0]
    slope0 = h - x[0] ** 2 - dl * t[0] * z[0] / 2
    expect['S'] = fmpq(0)   # S vanishes on the flow, by construction of x
    aval = {'t': t[0], 'x': x[0], 'x1': x1}
    for j in range(NJ + 1):
        aval['l%d' % j] = ls[j][0]
        aval['p%d' % j] = ps[j][0]
    aval.update(kv)
    apt = [fmpq(aval[n].numerator, aval[n].denominator) for n in ALPH]
    lane = decode_lane(chart)
    res = []
    for name, f in lane.items():
        got = f(*apt)
        res.append((name, got == expect[name], expect[name] != 0))
    return res


if __name__ == '__main__':
    t0 = time.time()
    rng = random.Random(20261210)
    for chart in 'ZCD':
        for trial in range(4):
            while True:
                try:
                    res = run(chart, rng)
                    break
                except AssertionError:      # a zero denominator at the random point: draw again
                    continue
            print(chart, trial, ' '.join(f'{n}:{"ok" if ok else "FAIL"}{"" if nz else "(0)"}' for n, ok, nz in res),
                  flush=True)
            assert all(ok for _, ok, _ in res)
    print('time %.1fs' % (time.time() - t0))
