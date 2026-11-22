"""M65 s8: exact rational re-evaluation (flint fmpq_mpoly, no ball arithmetic, no FastPoly) of CORE10's stage-9 core
and of the five informative stage-10 rows at the stored rational midpoints (1300 bits) of the certified zeros.
For each zero: log10 of |f| / f_abs(|point|) for core[0..4] and core[8, 5, 9, 6, 17] (exact rationals; -390 or so
means "zero to the stored precision"), and the exact determinant sign of the Jacobian of the square system (non-zero).
usage: s8_exact_check.py JSON [JSON ...]   -> runs/exact_check.txt"""
import sys, os, json, math
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import fmpq, fmpq_mat
import m65_core as MC

HERE = os.path.dirname(os.path.abspath(__file__))
core = MC.Core()
log = open(os.path.join(HERE, 'runs', 'exact_check.txt'), 'w')


def out(s):
    print(s, flush=True)
    log.write(s + '\n'); log.flush()


def lg(x):
    if x == 0:
        return -9999.0
    return (abs(int(x.p)).bit_length() - int(x.q).bit_length()) * math.log10(2)


for path in sys.argv[1:]:
    for k, z in enumerate(json.load(open(path))):
        S = MC.System(core, tuple(z['rows']), tuple(z['free']), {a: Fraction(b) for a, b in z['fixed'].items()})
        w = [MC.F2q(Fraction(x)) for x in z['w']]
        full = S.full(w)
        fabs = [abs(c) for c in full]
        rel = {}
        for j in list(range(5)) + list(MC.INFO):
            p = core.exact(j)
            pa = p.parent().from_dict({tuple(e): abs(c) for e, c in zip(p.monoms(), p.coeffs())}) if hasattr(p, 'parent') else None
            val = p(*full)
            if pa is None:
                sc = sum((abs(c) * math.prod(a ** e for a, e in zip(fabs, m)) for m, c in zip(p.monoms(), p.coeffs())), fmpq(0))
            else:
                sc = pa(*fabs)
            rel[j] = lg(val) - lg(sc)
        J = fmpq_mat([[core.exact(j).derivative(i)(*full) for i in S.unk] for j in S.eqs])
        dt = J.det()
        h, g, s = [float(Fraction(int(c.p), int(c.q))) for c in full[5:8]]
        out('%s[%d]: rows %s at (h, g, s) = (%.10f, %.10f, %.10f), g*v = %.4f: stage-9 core log10 rel = %s; rows 8,5,9,6,17: %s; '
            'det J %s 0' % (os.path.basename(path), k, z['rows'], h, g, s, g * (g - 4 * h + 4 * s),
                            ' '.join('%.0f' % rel[j] for j in range(5)), ' '.join('%.0f' % rel[j] for j in MC.INFO),
                            '>' if dt > 0 else ('<' if dt < 0 else '=')))
out('# done')
