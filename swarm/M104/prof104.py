"""M104 prior-art check: Newton-profile numbers of an msolve input under the scale family (unknown weights x lambda,
parameters 1), and the Kummer re-weighting of an existing input.
Last updated 2026-11-26 14:50 by the prior-art check of M104 (Claude Opus 5.5)

usage: prof104.py IN.ms --par t[,u] [--skip zg0,zg1]                       profile (rows that contain a skipped
                                                                            variable, the guard rows, are left out)
       prof104.py IN.ms --par t --rekummer OUT.ms --w v=k,...              write IN with v -> v^k (K70; sound for [1])
Profile: per row f, its terms as points (U, P) = (degree in the unknowns as written, i.e. already weighted, parameter
degree); lambda_c(f) = the least lambda >= 0 beyond which the top form of lambda U + P lies in U = U_max:
max over terms with U < U_max of (P - P_top) / (U_max - U), P_top = max P on U = U_max (0 if none exceeds).
Prints the distribution of lambda_c and, for lambda in a grid, the rows whose top form has no unknown or a pure
parameter monomial, and the mean parameter share P/(lambda U + P) of the top forms.
"""
import argparse, os, sys
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('inp'); ap.add_argument('--par', required=True); ap.add_argument('--skip', default='zg0,zg1,zg2')
ap.add_argument('--rekummer', default=''); ap.add_argument('--w', default='')
a = ap.parse_args()
P = msolve.parse_input(open(a.inp).read(), a.inp)
assert P.report.ok, P.report.summary()
names = list(P.variables)
par = [names.index(v) for v in a.par.split(',')]
skip = [names.index(v) for v in a.skip.split(',') if v in names]
unk = [j for j in range(len(names)) if j not in par and j not in skip]

if a.rekummer:
    K = {}
    for item in filter(None, a.w.split(',')):
        v, k = item.split('=')
        K[names.index(v)] = int(k)
    polys = []
    for f in P.polys:
        d = {}
        for e, c in f.items():
            e2 = tuple(x * K.get(j, 1) for j, x in enumerate(e))
            d[e2] = (d.get(e2, 0) + c) % P.char
        polys.append(d)
    info = msolve.write_input(a.rekummer, polys, P.char, variables=names, keep_unused=True)
    print('rekummer: wrote %s (%d polys, %d bytes)' % (a.rekummer, len(polys), info.nbytes))
    sys.exit(0)

rows = []
for f in P.polys:
    terms = list(f.keys())
    if any(e[j] for e in terms for j in skip):
        continue
    pts = sorted({(sum(e[j] for j in unk), sum(e[j] for j in par)) for e in terms})
    rows.append(pts)


def lam_c(pts):
    Um = max(u for u, _ in pts)
    Pt = max(p for u, p in pts if u == Um)
    best = Fraction(0)
    for u, p in pts:
        if u < Um and p > Pt:
            best = max(best, Fraction(p - Pt, Um - u))
    return best


lc = sorted(lam_c(r) for r in rows)
print('%s: %d rows (unknowns %s, parameters %s)' % (os.path.basename(a.inp), len(rows), [names[j] for j in unk],
                                                    [names[j] for j in par]))
print('  lambda_c per row (sorted): %s' % ', '.join('%.3g' % float(x) for x in lc))
print('  rows (U_max, P_max, P on the U_max face): %s' % [(max(u for u, _ in r), max(p for _, p in r),
                                                           max(p for u, p in r if u == max(v for v, _ in r)))
                                                          for r in rows])
for lam in (Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3), Fraction(4)):
    nounk = pure = 0
    share = 0.0
    for r in rows:
        D = max(lam * u + p for u, p in r)
        top = [(u, p) for u, p in r if lam * u + p == D]
        nounk += all(u == 0 for u, _ in top)
        pure += any(u == 0 for u, _ in top)
        share += float(max(p for _, p in top) / D)
    print('  lambda %-4s top forms: no unknown %d, pure parameter monomial %d, mean max parameter share %.2f'
          % (lam, nounk, pure, share / len(rows)))
