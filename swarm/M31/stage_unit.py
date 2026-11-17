"""At a rational point: the smallest nominal stage at which the (AX)(i) conditions are the unit ideal (pure stages),
and dimension / degree of the solution set at each stage (msolve mod p, reduced coefficients).
usage (plain shell): python3 stage_unit.py h0 g0 s0 [L]"""
import sys, os
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qexp, slices
h0, g0, s0 = sys.argv[1:4]
L = int(sys.argv[4]) if len(sys.argv) > 4 else 10
p = 65521
E = qexp.QEng(L, h0, g0, s0, verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
by_pass, elim = slices.passes(E, w0=5)
for w in range(5, L + 1):
    ps = by_pass[w]
    vs = slices.used(ps, E.names)
    if not ps:
        print('stage <= %d: no condition left after the elimination' % w); continue
    info = slices.gb_info(slices.msolve([slices.fmt(f, E.names, p) for f in ps], vs, p, 'su_tmp.ms'), vs, p)
    print('stage <= %d: %d conditions in %d unknowns %s: (GB size, dim, degree) = %s' % (w, len(ps), len(vs), vs if len(vs) <= 12 else '', info), flush=True)
