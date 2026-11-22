"""X41 prior-art test (I3): ranks of J (jL.py) at points of L.

usage: jrank.py L [p]
Prints: degrees of the entries; the cumulative rank of J by stage at random rational (h0, g0, a) (exact over Q) and,
mod p, on the special lines of the (h0, g0)-plane with random a; a kernel vector where the rank drops.
"""
import sys, os, json, gzip, random
from fractions import Fraction
from flint import fmpq_mat, fmpq, nmod_mat, fmpq_mpoly_ctx, Ordering

HERE = os.path.dirname(os.path.abspath(__file__))


def load(L, suf=''):
    with gzip.open(os.path.join(HERE, 'runs', 'J_L%d%s.json.gz' % (L, suf)), 'rt') as fh:
        d = json.load(fh)
    names = d['names']; cols = d['cols']; avars = d['avars']
    par = ['h0', 'g0'] + avars
    idx = [names.index(n) for n in par]
    rows = []
    for st, lab, row in d['rows']:
        r = {}
        for v, poly in row.items():
            terms = []
            for k, c in poly.items():
                e = list(map(int, k.split(',')))
                assert all(e[i] == 0 for i in range(len(names)) if i not in idx), (lab, v)
                terms.append((tuple(e[i] for i in idx), Fraction(c)))
            r[v] = terms
        rows.append((st, lab, r))
    return par, cols, rows


def ev_terms(terms, pt, p=None):
    s = 0
    for e, c in terms:
        t = c
        for x, k in zip(pt, e):
            if k:
                t = t * x ** k
        s += t
    if p is None:
        return s
    return (s.numerator * pow(s.denominator, -1, p)) % p


def matrix(par, cols, rows, pt, p=None, maxstage=99, colsel=None):
    colsel = colsel or cols
    R = [r for st, lab, r in rows if st <= maxstage]
    M = [[ev_terms(r[v], pt, p) if v in r else 0 for v in colsel] for r in R]
    if p is None:
        return fmpq_mat(len(M), len(colsel), [fmpq(x.numerator, x.denominator) for row in M for x in row])
    return nmod_mat(len(M), len(colsel), [x for row in M for x in row], p)


def degrees(par, cols, rows):
    na = len(par) - 2
    dmax = {}
    for st, lab, r in rows:
        for v, terms in r.items():
            da = max(sum(e[2:]) for e, c in terms)
            dhg = max(e[0] + e[1] for e, c in terms)
            o = dmax.get(v, (0, 0, 0))
            dmax[v] = (max(o[0], da), max(o[1], dhg), max(o[2], len(terms)))
    return dmax


if __name__ == '__main__':
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    p = int(sys.argv[2]) if len(sys.argv) > 2 else 65521
    random.seed(20261122 + L)
    par, cols, rows = load(L)
    print('L=%d: %d rows x %d cols; parameters %s' % (L, len(rows), len(cols), par))
    dm = degrees(par, cols, rows)
    print('max degree in a / in (h0,g0) / terms, per column:')
    print('  ' + ' '.join('%s:%d/%d/%d' % (v, *dm[v]) for v in cols))
    # cumulative ranks, exact over Q, at random rational points
    for trial in range(3):
        pt = [Fraction(random.randint(-30, 30), random.randint(1, 9)) for _ in par]
        while pt[0] == 0 or pt[1] == 0:
            pt = [Fraction(random.randint(-30, 30), random.randint(1, 9)) for _ in par]
        out = []
        for w in range(5, L + 1):
            cw = sorted(set(v for st, lab, r in rows if st <= w for v in r), key=cols.index)
            M = matrix(par, cols, rows, pt, None, w, cw)
            M0 = matrix(par, cols, rows, pt, None, w, [c for c in cw if c != 's0'])
            out.append('st%d: rk %d/%d (without s0: %d/%d)' % (w, M.rank(), len(cw), M0.rank(), len(cw) - 1))
        print('Q, random point (h0,g0,a) = %s:\n   %s' % ([str(x) for x in pt], '; '.join(out)))
    # special lines of the (h0, g0)-plane, mod p, random a
    lines = {'h0=0': lambda t: (0, t), 'g0=-16h0': lambda t: (t, -16 * t), 'g0=-8h0': lambda t: (t, -8 * t),
             'g0=4h0': lambda t: (t, 4 * t), 'g0=2h0': lambda t: (t, 2 * t), 'g0=-24h0': lambda t: (t, -24 * t),
             'g0=8h0': lambda t: (t, 8 * t), 'g0=-14h0': lambda t: (t, -14 * t), '4h0+5g0=0': lambda t: (5 * t, -4 * t),
             '192h^3-72h^2g-17hg^2-g (h=1)': None, 'generic': lambda t: (Fraction(random.randint(1, 10 ** 6)), t)}
    for name, f in lines.items():
        if f is None:
            continue
        t = Fraction(random.randint(1, 10 ** 6), random.randint(1, 10 ** 3))
        h0, g0 = f(t)
        pt = [Fraction(h0), Fraction(g0)] + [Fraction(random.randint(1, 10 ** 6)) for _ in par[2:]]
        M = matrix(par, cols, rows, pt, p)
        M0 = matrix(par, cols, rows, pt, p, colsel=[c for c in cols if c != 's0'])
        rk = M.rank(); rk0 = M0.rank()
        msg = '%-12s mod %d: rank %d/%d (without s0: %d/%d)' % (name, p, rk, len(cols), rk0, len(cols) - 1)
        if rk < len(cols):
            # kernel vector: nullspace of M
            X, nul = M.nullspace()
            ker = []
            for j in range(nul):
                vec = [int(X[i, j]) for i in range(len(cols))]
                ker.append({cols[i]: (x if x <= p // 2 else x - p) for i, x in enumerate(vec) if x})
            msg += '; kernel %s' % ker
        print(msg)
