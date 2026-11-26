"""M94: the SB chain of M40's stage-9 model at g = 0 (exact, on M56's Q-model swarm/M56/runs/qmodel.pkl).

The 28 even invariant conditions F(y; h, g, s) of stages 5..9 are affine in the coordinates of levels >= 6
(y_hi: e6_*, e7_*, e8_*, free ones included):  F = F_0(y_lo) + A(y_lo; h, g, s) y_hi,  y_lo = levels 3..5.
At random rational (y_lo, h, s) this script computes, at g = G (default 0) and at a generic g:
  - rank A, and the kernel of A (columns: all level >= 6 coordinates);
  - whether the column of e7_1 lies in the span of the level-8 columns (SB_7 invisible at g = 0);
  - the best compensation of e6_2 by the other level-7/8 coordinates: the rows on which
    A (e6_2 + sum_j beta_j c_j) cannot be made zero.
Checks that the statements do not depend on y_lo by repeating at several random points.
usage: sbchain.py [NPOINTS] [SEED]
"""
import pickle, os, sys, random
from fractions import Fraction
from flint import fmpq, fmpq_mat

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Q = pickle.load(open(os.path.join(ROOT, 'swarm/M56/runs/qmodel.pkl'), 'rb'))
names = Q['names']; ix = {n: i for i, n in enumerate(names)}
labels = Q['inv_labels']
HI = [n for n in names[:33] if int(n[1]) >= 6]
LO = [n for n in names[:33] if int(n[1]) <= 5]
FREE = ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')


def F2q(c):
    c = Fraction(c)
    return fmpq(c.numerator, c.denominator)


def build(vals):
    """A (28 x len(HI)) and F_0 at the values vals (dict name -> Fraction) of LO and ph, pg, ps"""
    A = [[Fraction(0)] * len(HI) for _ in labels]
    F0 = [Fraction(0)] * len(labels)
    hi_idx = {ix[n]: j for j, n in enumerate(HI)}
    for r, lab in enumerate(labels):
        for m, c in Q['inv'][lab].items():
            c = Fraction(c)
            his = [(i, e) for i, e in enumerate(m) if e and i in hi_idx]
            assert sum(e for _, e in his) <= 1, ('not affine in levels >= 6', lab, m)
            v = c
            for i, e in enumerate(m):
                if e and i not in hi_idx:
                    v *= vals[names[i]] ** e
            if his:
                A[r][hi_idx[his[0][0]]] += v
            else:
                F0[r] += v
    return A, F0


def mat(rows):
    return fmpq_mat(len(rows), len(rows[0]), [F2q(x) for row in rows for x in row])


def solve_ls(Acols, b):
    """is b in span(Acols)?  returns (True, coefficients) or (False, None); exact"""
    n = len(b); k = len(Acols)
    M = fmpq_mat(n, k + 1, [F2q(Acols[j][i]) if j < k else F2q(b[i]) for i in range(n) for j in range(k + 1)])
    R, rk = M.rref()
    # inconsistent iff a pivot in the last column
    piv = []
    r = 0
    for c in range(k + 1):
        if r < n and R[r, c] != 0:
            piv.append(c); r += 1
    if k in piv:
        return False, None
    sol = [Fraction(0)] * k
    for r, c in enumerate(piv):
        sol[c] = Fraction(int(R[r, k].p), int(R[r, k].q))
    return True, sol


def col(A, name):
    j = HI.index(name)
    return [A[r][j] for r in range(len(labels))]


def main():
    npts = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 94)
    print('# HI coordinates:', ' '.join(HI))
    for t in range(npts):
        vals = {n: Fraction(rnd.randint(-9, 9), rnd.randint(1, 5)) for n in LO}
        vals['ph'] = Fraction(rnd.randint(1, 9), rnd.randint(1, 5)); vals['ps'] = Fraction(rnd.randint(1, 9), rnd.randint(1, 5))
        for gname, gval in (('g = 0', Fraction(0)), ('g = 7/3', Fraction(7, 3))):
            vals['pg'] = gval
            A, F0 = build(vals)
            rk = mat(A).rank()
            print('point %d, %s: rank A = %d of %d columns (kernel dimension %d)' % (t, gname, rk, len(HI), len(HI) - rk))
            if gval != 0:
                continue
            l8 = [n for n in HI if n.startswith('e8')]
            ok, sol = solve_ls([col(A, n) for n in l8], col(A, 'e7_1'))
            print('   e7_1 column in span(level-8 columns): %s' % ok, '' if not ok else
                  '; compensation ' + ', '.join('%s: %s' % (n, -c) for n, c in zip(l8, sol) if c))
            # e6_2: compensate by all level-7 (except e7_1) and level-8 coordinates; which rows remain?
            others = [n for n in HI if n not in ('e6_2',) and not n.startswith('e6')]
            c6 = col(A, 'e6_2')
            rows = list(range(len(labels)))
            # try: A e6_2 + sum beta_j c_j supported on the single row R9 = (9,(4,0,1))
            r9 = labels.index((9, (4, 0, 1)))
            keep = [r for r in rows if r != r9]
            ok2, sol2 = solve_ls([[col(A, n)[r] for r in keep] for n in others], [c6[r] for r in keep])
            print('   e6_2 column, off row (9,(4,0,1)), in span(level-7/8 columns): %s' % ok2)
            if ok2:
                comp = {n: -c for n, c in zip(others, sol2) if c}
                res9 = c6[r9] + sum(comp[n] * col(A, n)[r9] for n in comp)
                Lq = -(2 * vals['e3_3'] + vals['ph'] ** 2)       # at g = 0: Lq = q + 4hs - h^2, q = -2 e3_3 - 4hs
                print('      compensation:', ', '.join('%s: %s' % (n, c) for n, c in comp.items()))
                print('      Lq = %s; e7_2 / Lq = %s' % (Lq, (comp.get('e7_2', 0) / Lq) if Lq else 'n/a'))
                print('      remaining entry on row (9,(4,0,1)): kappa_6 =', res9)
            # which rows does e6_2 hit with level >= 7 compensation only on z-free rows (levels 8)?
            ok3, sol3 = solve_ls([[col(A, n)[r] for r in keep] for n in l8], [c6[r] for r in keep])
            print('   (control) e6_2 off row R9 in span(level-8 columns only): %s' % ok3)


if __name__ == '__main__':
    main()
