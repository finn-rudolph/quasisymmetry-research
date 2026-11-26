"""Referee of M94: Facts 2 and 3 of swarm/M94/theorem.md as identities, read independently off M56's Q-model.

(a) For every coordinate of levels >= 6 (free ones included) and every one of the 28 even rows: its coefficient
    (the model is affine in levels >= 6, asserted) as a polynomial in (y_lo, h, g, s).  Printed: the columns of
    e5_1 (affine part), e6_2, e7_1 at their first stage, and of all level-8 coordinates on the stage-9 rows.
(b) The identity behind Fact 3: at g = 0 the e7_1 column and the e8_3 column are both multiples of the unit vector
    of row (9,(4,1,0)), so k0 = e7_1 - (col_e7_1 / col_e8_3) e8_3 is in the kernel of A(g = 0) identically.
(c) Ranks of the REDUCED matrix (14 columns: the free coordinates e7_4, e8_0, e8_2, e8_5, e8_6 set to 0, as in
    Proposition P) and of the 19-column matrix, at random rational points, g = 0 and g != 0.
(d) k1 in the reduced model: e6_2 + (reduced level-7/8 coordinates) mapping to kappa_6 e_(9,(4,0,1)) at g = 0.
Exact (python-flint / Fraction over Q).  usage: ref_sbchain.py [NPOINTS] [SEED]
"""
import pickle, os, sys, random
from fractions import Fraction
from flint import fmpq, fmpq_mat

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
Q = pickle.load(open(os.path.join(ROOT, 'swarm/M56/runs/qmodel.pkl'), 'rb'))
names = Q['names']; ix = {n: i for i, n in enumerate(names)}
labels = Q['inv_labels']
FREE = ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')
HI19 = [n for n in names[:33] if int(n[1]) >= 6]
HI14 = [n for n in HI19 if n not in FREE]
LO = [n for n in names[:33] if int(n[1]) <= 5]
hiset = {ix[n] for n in HI19}


def mono(m):
    return '*'.join(('%s^%d' % (names[i], e)) if e > 1 else names[i] for i, e in enumerate(m) if e) or '1'


def column(name):
    """coefficient polynomial of `name` in each row: {row: {monomial: coeff}} (monomials without HI variables)"""
    j = ix[name]
    out = {}
    for r, lab in enumerate(labels):
        for m, c in Q['inv'][lab].items():
            his = [i for i, e in enumerate(m) if e and i in hiset]
            assert sum(m[i] for i in his) <= 1, 'not affine'
            if his == [j]:
                mm = list(m); mm[j] = 0
                out.setdefault(r, {})
                out[r][tuple(mm)] = out[r].get(tuple(mm), 0) + Fraction(c)
    return {r: {m: c for m, c in d.items() if c} for r, d in out.items() if any(d.values())}


def show(d):
    return ' + '.join('%s*%s' % (c, mono(m)) for m, c in sorted(d.items(), key=lambda t: (sum(t[0]), t[0])))


def at(d, vals):
    tot = Fraction(0)
    for m, c in d.items():
        v = Fraction(c)
        for i, e in enumerate(m):
            if e:
                v *= vals[names[i]] ** e
        tot += v
    return tot


def matrix(cols, vals, rows=None):
    rows = range(len(labels)) if rows is None else rows
    return [[at(cols[n].get(r, {}), vals) for n in cols] for r in rows]


def rank(M):
    return fmpq_mat(len(M), len(M[0]), [fmpq(x.numerator, x.denominator) for row in M for x in row]).rank()


def main():
    npts = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 4994)
    cols = {n: column(n) for n in HI19}
    print('# (a) columns (rows labelled (stage, (a, b, c)) = coefficient of x^a y^b z^c)')
    for n in ('e6_2', 'e7_1'):
        print('%s:' % n)
        for r, d in sorted(cols[n].items()):
            if labels[r][0] <= {'e6_2': 8, 'e7_1': 9}[n]:
                print('   row %s: %s' % (labels[r], show(d)))
    print('level-8 columns (all their rows; they enter only stage 9):')
    for n in HI19:
        if n.startswith('e8'):
            print('   %s: %s' % (n, '; '.join('%s: %s' % (labels[r], show(d)) for r, d in sorted(cols[n].items()))))
    # (b)
    r41 = labels.index((9, (4, 1, 0))); r40 = labels.index((9, (4, 0, 1)))
    g0 = lambda d: {m: c for m, c in d.items() if m[ix['pg']] == 0}
    e71 = {r: g0(d) for r, d in cols['e7_1'].items() if g0(d)}
    e83 = {r: g0(d) for r, d in cols['e8_3'].items() if g0(d)}
    print('# (b) at g = 0: e7_1 column supported on rows %s, e8_3 column on rows %s' %
          ([labels[r] for r in e71], [labels[r] for r in e83]))
    print('    e7_1 on (9,(4,1,0)): %s;  e8_3 on (9,(4,1,0)): %s' % (show(e71.get(r41, {})), show(e83.get(r41, {}))))
    ok_b = set(e71) == {r41} and set(e83) == {r41} and all(sum(m) == 0 for m in e83[r41])
    print('    => k0 = e7_1 - (col_e7_1 / col_e8_3) e8_3 is in ker A(g = 0) for ALL (y_lo, h, s): %s' % ok_b)
    # (c), (d)
    print('# (c) ranks at random rational points: reduced (14 columns) and full (19 columns)')
    for t in range(npts):
        vals = {n: Fraction(rnd.randint(-9, 9), rnd.randint(1, 7)) for n in LO}
        vals['ph'] = Fraction(rnd.randint(1, 9), rnd.randint(1, 5)); vals['ps'] = Fraction(rnd.choice([-1, 1]) * rnd.randint(1, 9), rnd.randint(1, 5))
        line = []
        for gv in (Fraction(0), Fraction(rnd.randint(1, 9), rnd.randint(2, 9))):
            vals['pg'] = gv
            r14 = rank(matrix({n: cols[n] for n in HI14}, vals))
            r19 = rank(matrix(cols, vals))
            line.append('g = %s: rank14 %d, rank19 %d' % (gv, r14, r19))
        vals['pg'] = Fraction(0)
        # (d): e6_2 column against the reduced level-7/8 columns and the unit vector of row (9,(4,0,1))
        others = [n for n in HI14 if n[1] in '78']
        A = matrix({n: cols[n] for n in others}, vals)
        b = [at(cols['e6_2'].get(r, {}), vals) for r in range(len(labels))]
        unit = [Fraction(1 if r == r40 else 0) for r in range(len(labels))]
        rk_o = rank(A); rk_ou = rank([a + [u] for a, u in zip(A, unit)])
        rk_oub = rank([a + [u, bb] for a, u, bb in zip(A, unit, b)]); rk_ob = rank([a + [bb] for a, bb in zip(A, b)])
        k1 = (rk_oub == rk_ou) and (rk_ob > rk_o)
        line.append('k1 exists in the reduced model with kappa_6 != 0: %s (ranks %d %d %d %d)' % (k1, rk_o, rk_ou, rk_ob, rk_oub))
        print('point %d: %s' % (t, ' | '.join(line)))


if __name__ == '__main__':
    main()
