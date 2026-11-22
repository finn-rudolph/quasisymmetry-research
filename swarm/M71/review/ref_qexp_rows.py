"""Referee check of M71 Prop. N / Prop. E's premise: qexp's rows ARE the Cartesian Taylor coefficients of T, D of the chi
that M31's recipe builds from the adapted variables (code correctness of swarm/M31/qexp.py, read-only import).

For stages w = 5..8, qexp (no c-jet solved: QEng.val empty, all variables symbolic) gives T, D to total degree w - 4;
every coefficient of total degree w - 4 is evaluated at random rationals for (h0, g0, s0, a_n, s_j, nr_n, ni_n, c-jets).
The same coefficients are computed here independently: the recipe of M31 theorem.md Sec. 1.1 (c_1 = (1 - i a)/m,
lambda = c_1'/c_1, (E0) for g, Lemma 3 (b) for gamma_3, c_3 = gamma_3 c_1^2/conj(c_1)) in exact Fractions, chi and the
fields with the sympy engine of ref_cart_L13.py (no M25/M31/M71 code). Every coefficient must agree exactly.
Stages 5-8: qexp's symbolic polynomials evaluated at the point; stages 9-11: qexp's own code run on the numeric point
(h0, g0, s0 numeric in its constructor, every other generator replaced by its value).
Usage: python swarm/M71/review/ref_qexp_rows.py [seeds]
"""
import sys, random, hashlib
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/M31')
sys.path.insert(0, 'swarm/M71/review')
import qexp
import ref_cart_L13 as rc
from flint import fmpq


def series_recipe(L, val, bad=False):
    """c_1 to X-order L - 1, c_3 to X-order L - 3 as lists of (re, im) Fractions (qexp normal form)"""
    n = L - 1
    a1 = val['g0'] / 2 - 2 * val['h0'] + 2 * val['s0']
    pim = val['h0'] - val['g0'] / 2 - 2 * val['s0']
    a = [Fr(0), a1] + [val['a%dv' % i] for i in range(2, n + 1)]
    mr = [Fr(1), Fr(-1)] + [val['nr%d' % i] for i in range(2, n + 1)]
    mi = [Fr(0), pim] + [val['ni%d' % i] for i in range(2, n + 1)]
    s = [val['s0']] + [val['s%dv' % j] for j in range(1, L - 2)]
    s = (s + [Fr(0)] * (n + 1))[:n + 1]
    mul, inv, der = rc.smul, rc.sinv, rc.sder

    def cmul(A, B):
        return ([x - y for x, y in zip(mul(A[0], B[0], n), mul(A[1], B[1], n))],
                [x + y for x, y in zip(mul(A[0], B[1], n), mul(A[1], B[0], n))])

    def cinv(A):
        d = inv([x + y for x, y in zip(mul(A[0], A[0], n), mul(A[1], A[1], n))], n)
        return (mul(A[0], d, n), [-v for v in mul(A[1], d, n)])

    c1 = cmul(([Fr(1)] + [Fr(0)] * n, [-v for v in a]), cinv((mr, mi)))
    lam = cmul((der(c1[0]) + [Fr(0)], der(c1[1]) + [Fr(0)]), cinv(c1))      # valid to X^(n-1)
    k, h = lam
    n3 = L - 3
    t = lambda v: v[:n3 + 1]
    m3 = lambda u, v: mul(t(u), t(v), n3)
    ka = mul(k, a, n)
    num = [2 * x for x in der(ka)[:n3 + 1]]
    num = [x + 4 * y for x, y in zip(num, m3(k, h))]
    num = [x - 4 * y for x, y in zip(num, m3([p + q for p, q in zip(m3(k, k), m3(h, h))], a))]
    num = [x - 4 * y for x, y in zip(num, m3(k, s))]
    opa = mul(a, a, n)
    opa[0] += 1                                              # 1 + a^2
    g = mul(num, inv(t(opa), n3), n3)
    c5 = -4 if bad else -5                                   # negative control: -5 -> -4
    re24 = [c5 * x - 3 * y + 3 * z - 2 * w for x, y, z, w in zip(m3(k, k), m3(h, h), der(k)[:n3 + 1], m3(g, a))]
    im24 = [2 * x - 6 * y + z for x, y, z in zip(g, m3(k, h), der(h)[:n3 + 1])]
    gam = ([v / 24 for v in re24], [v / 24 for v in im24])
    c1t = (t(c1[0]), t(c1[1]))
    c1sq = (
        [x - y for x, y in zip(m3(c1t[0], c1t[0]), m3(c1t[1], c1t[1]))], [2 * x for x in m3(c1t[0], c1t[1])])
    cc = inv(t([x + y for x, y in zip(mul(c1[0], c1[0], n), mul(c1[1], c1[1], n))]), n3)   # 1/|c_1|^2
    cb = (m3(c1t[0], cc), m3(c1t[1], cc))                    # 1/conj(c_1) = c_1/|c_1|^2
    g1 = (
        [x - y for x, y in zip(m3(gam[0], c1sq[0]), m3(gam[1], c1sq[1]))],
        [x + y for x, y in zip(m3(gam[0], c1sq[1]), m3(gam[1], c1sq[0]))])
    c3 = ([x - y for x, y in zip(m3(g1[0], cb[0]), m3(g1[1], cb[1]))],
          [x + y for x, y in zip(m3(g1[0], cb[1]), m3(g1[1], cb[0]))])
    return list(zip(c1[0], c1[1])), list(zip(c3[0], c3[1]))


def run(L, seed, bad_dict=False):
    rng = random.Random(seed)
    rq = lambda: Fr(rng.randint(-7, 7), rng.randint(1, 6))
    names = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False).names if L <= 8 else None
    if names is None:      # stages >= 9: numeric run of the same qexp code (generators replaced by constants)
        E = qexp.QEng(L, '1', '1', '1', verbose=False)
        names = E.names
    val = {}
    for nm in names:
        val[nm] = rq()
    val['g0'] = val['g0'] or Fr(3)
    val['zg'] = 1 / val['g0']
    if L <= 8:
        E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False)
    else:
        E = qexp.QEng(L, str(val['h0']), str(val['g0']), str(val['s0']), verbose=False)
        for nm in names:
            if nm not in ('h0', 'g0', 's0', 'zg'):
                E.gen[nm] = E.c(val[nm])
    chi, ls = E.chi_at_stage(L)
    res = E.fields(chi)
    pts = [fmpq(val[nm].numerator, val[nm].denominator) for nm in E.names]
    q = lambda v: rc.QQ(v.numerator, v.denominator) * rc.ONE
    c1, c3 = series_recipe(L, val, bad_dict)
    cs = {1: [(q(x), q(y)) for x, y in c1], 3: [(q(x), q(y)) for x, y in c3]}
    for m in range(5, L + 1, 2):
        cs[m] = [(q(val['cr%d_%d' % (m, j)]), q(val['ci%d_%d' % (m, j)])) for j in range(L - m + 1)]
    mychi = rc.chi_of(cs, L)
    D = L
    B = rc.grad(mychi); F = rc.dot(B, B, D - 1); gF = rc.grad(F); G = rc.dot(B, gF, D - 2); gG = rc.grad(G)
    H = rc.dot(B, gG, D - 3); N = rc.cross(gF, gG, D - 3); W = rc.dot(N, B, D - 3)
    mine = dict(T=rc.dot(N, rc.grad(H), D - 4), D=rc.dot(N, rc.grad(W), D - 4))
    nck, bad, nonzero = 0, 0, 0
    for nm in ('T', 'D'):
        ser, Nn = res[nm]
        for e in [(i, j, l) for i in range(D - 3) for j in range(D - 3) for l in range(D - 3) if i + j + l == D - 4]:
            qv = ser[e](*pts) if e in ser else fmpq(0)
            qv = Fr(int(qv.p), int(qv.q))
            mv = rc.num(rc.coef(mine[nm], e))
            nck += 1
            bad += (qv != mv)
            nonzero += (mv != 0)
    print('%sstage %d seed %d: %d coefficients of T, D of total degree %d compared (%d non-zero), mismatches %d'
          % ('NEGATIVE CONTROL (gamma_3: -5 -> -4) ' if bad_dict else '', L, seed, nck, D - 4, nonzero, bad), flush=True)
    return (bad > 0) if bad_dict else (bad == 0 and nonzero > 0)


if __name__ == '__main__':
    print('swarm/M31/qexp.py sha256', hashlib.sha256(open('swarm/M31/qexp.py', 'rb').read()).hexdigest())
    seeds = [int(v) for v in sys.argv[1:]] or [1, 2]
    oks = [run(L, s) for L in (5, 6, 7, 8, 9, 10, 11) for s in seeds]
    oks.append(run(7, seeds[0], bad_dict=True))
    print('ALL OK' if all(oks) else 'FAILED', '(%d runs)' % len(oks))
