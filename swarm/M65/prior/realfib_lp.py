"""M65 prior: from saved msolve real boxes of the stage-9 fibre at a rational point P, evaluate the informative stage-10
rows of CORE10 (core[8] ~ F1, core[5] ~ F2, core[9], core[6], core[17]) exactly at the box midpoints (signs certified
as in realfib.py), and ask:
  (a) LP: is there a constant vector c with sum_j c_j f_j(y) > 0 at EVERY real point y of the fibre?  Positivity is
      scale-invariant per point, so each point's 5-vector is normalised to unit length first (exact values -> float
      after normalisation by the exact max-abs entry); 0 in the convex hull of the normalised vectors <=> no such c.
  (b) the same for every pair and triple of rows (is any sub-family of constant sign after a fixed combination?).
Usage: realfib_lp.py h,g,s BOXES_FILE
"""
import sys, os, itertools
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from flint import fmpq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from realfib import load_core, specialise, to_mpoly, absify, parse_boxes  # noqa: E402

ROWS = (8, 5, 9, 6, 17)


def certified_values(core, par, boxes):
    vals = {}
    for j in ROWS:
        f = to_mpoly(specialise(core[j], par))
        ders = [absify(f.derivative(i)) for i in range(5)]
        out = []
        for box in boxes:
            m = [(lo + hi) / 2 for lo, hi in box]
            r = [(hi - lo) / 2 for lo, hi in box]
            mq = [fmpq(v.numerator, v.denominator) for v in m]
            aq = [fmpq(abs(v).numerator, abs(v).denominator) + fmpq(w.numerator, w.denominator) for v, w in zip(m, r)]
            val = f(*mq)
            E = sum((fmpq(w.numerator, w.denominator) * d(*aq) for w, d in zip(r, ders)), fmpq(0))
            assert abs(val) > E, (j, 'sign not certified')
            out.append(Fraction(int(val.p), int(val.q)))
        vals[j] = out
    return vals


def positive_combination(V):
    """V: n x k float array of unit rows. Feasibility of c with V c >= 1 (equivalent to V c > 0 by scaling)."""
    n, k = V.shape
    res = linprog(np.zeros(k), A_ub=-V, b_ub=-np.ones(n), bounds=[(None, None)] * k, method='highs')
    return res.status == 0, (res.x if res.status == 0 else None)


def main():
    par = tuple(Fraction(x) for x in sys.argv[1].split(','))
    boxes = parse_boxes(open(sys.argv[2]).read())
    core = load_core()
    vals = certified_values(core, par, boxes)
    n = len(boxes)
    print('P = (%s, %s, %s): %d real points; all %d x %d signs certified' % (par + (n, n, len(ROWS))))
    # per point: normalise by max |entry| exactly, then float
    M = []
    for k in range(n):
        v = [vals[j][k] for j in ROWS]
        mx = max(abs(x) for x in v)
        M.append([float(x / mx) for x in v])
    M = np.array(M)
    M = M / np.linalg.norm(M, axis=1)[:, None]
    for size in (1, 2, 3, 4, 5):
        feas = []
        for sub in itertools.combinations(range(len(ROWS)), size):
            ok, c = positive_combination(M[:, sub])
            if ok:
                feas.append(tuple(ROWS[i] for i in sub))
        print('  subsets of size %d with a constant combination positive at all %d real points: %s'
              % (size, n, feas if feas else 'none'))
    # smallest normalised obstruction: how close is the 5-vector to 0 relative to the scale of each row?
    print('  sign patterns (rows %s):' % (ROWS,), ' '.join(''.join('+' if vals[j][k] > 0 else '-' for j in ROWS)
                                                            for k in range(n)))
    pats = set(''.join('+' if vals[j][k] > 0 else '-' for j in ROWS) for k in range(n))
    print('  distinct sign patterns: %d of 32; antipodal pairs present: %d'
          % (len(pats), sum(1 for p in pats if p.translate(str.maketrans('+-', '-+')) in pats) // 2))


if __name__ == '__main__':
    main()
