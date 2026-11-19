"""M43 checker B (Singular does all arithmetic; Python only writes text) for the exact slice certificate at p0.
Text written: the raw stage-<=10 conditions of (AX)(i) at p0 = (1,-2,3/2) (exporter swarm/M31/qexp.py, each row
cleared to integer coefficients), the pivot sequence (variable, row label) recorded by check_cert_flint.py (used only as
instructions: Singular checks that each pivot row is linear in its variable with a non-zero constant coefficient),
the certificate polynomials g_i (M42 slice core) and the cofactors a_i (runs/cert_p0_cof.out).
Singular: substitutes the pivots into all rows (each derived row is then in the raw ideal), checks that the derived row
of each label is proportional to g_i, and checks sum_i a_i g_i - 1 == 0.  Output lines PIVOT_OK, PROP_OK, IDENTITY_OK
must all read 1, and the output must contain no error.
usage: check_cert_singular.py [--fault]"""
import sys, os, json, time, subprocess
from fractions import Fraction
from math import lcm, gcd
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M31')); sys.path.insert(0, HERE)
import qexp
from singrun import run_sing

FAULT = '--fault' in sys.argv
t0 = time.time()
E = qexp.QEng(10, '1', '-2', '3/2', verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
names = E.names
V = sorted({names[i] for st, lab, f in E.conditions for i, d in enumerate(f.degrees()) if d})


def int_text(dct, vnames):
    """{exponent tuple: Fraction-like} -> integer-cleared Singular text"""
    fr = {e: Fraction(int(c.p), int(c.q)) if hasattr(c, 'p') else Fraction(c) for e, c in dct.items()}
    den = 1
    for c in fr.values():
        den = lcm(den, c.denominator)
    ts = []
    for e, c in fr.items():
        mono = '*'.join('%s^%d' % (n, k) for n, k in zip(vnames, e) if k)
        ts.append('(%d)%s' % (int(c * den), '*' + mono if mono else ''))
    return '+'.join(ts) if ts else '0'


labs = [lab for st, lab, f in E.conditions]
rows = [int_text({tuple(int(m[names.index(v)]) for v in V): c for m, c in f.to_dict().items()}, V) for st, lab, f in E.conditions]
piv = json.load(open(os.path.join(HERE, 'runs', 'cert_p0_pivots.json')))
X = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']
d = json.load(open(os.path.join(HERE, '..', 'M42', 'runs', 'core_1_m2_3o2_L10.json')))['stage10']
assert d['vars'] == X
emb = lambda e: tuple(e[X.index(v)] if v in X else 0 for v in V)
gs = [int_text({emb(tuple(e)): Fraction(c) for e, c in P}, V) for P in d['polys']]
cof = open(os.path.join(HERE, 'runs', 'cert_p0_cof.out')).read().rstrip('\n').split('\n')
if FAULT:
    k = max(i for i, l in enumerate(cof) if l != '0')
    cof[k] = cof[k] + '+(1)*s1v^3'
scr = ['ring r = 0, (%s), dp;' % ','.join(V), 'ideal R = %s;' % ',\n'.join(rows), 'int ok = 1; int j; poly f; poly c; number cc; poly ex;']
for v, lab, st in piv['pivots']:
    k = labs.index(lab) + 1
    scr.append('f = R[%d]; c = diff(f, %s); if (deg(c) != 0 || c == 0 || diff(c, %s) != 0) { ok = 0; print("BAD PIVOT %s"); }' % (k, v, v, v))
    scr.append('cc = leadcoef(c); ex = (%s * cc - f) / cc; R[%d] = 0; for (j = 1; j <= ncols(R); j++) { R[j] = subst(R[j], %s, ex); }' % (v, k, v))
scr.append('print("PIVOT_OK " + string(ok));')
scr.append('ideal Gc = %s;' % ',\n'.join(gs))
scr.append('int pok = 1; poly h;')
for i, lab in enumerate(piv['g_labels']):
    k = labs.index(lab) + 1
    scr.append('h = R[%d]; if (h == 0 || h * leadcoef(Gc[%d]) - Gc[%d] * leadcoef(h) != 0) { pok = 0; print("NOT PROPORTIONAL %d"); }' % (k, i + 1, i + 1, i))
scr.append('print("PROP_OK " + string(pok));')
scr.append('poly S = 0; poly a;')
for i, line in enumerate(cof):
    if line != '0':
        scr.append('a = %s;' % line)
        scr.append('S = S + a * Gc[%d];' % (i + 1))
scr.append('print("IDENTITY_OK " + string(S == 1));')
scr.append('print("SIZE_S " + string(size(S)));')
scr.append('quit;')
text = '\n'.join(scr) + '\n'
print('script %.1f MB, %.1fs' % (len(text) / 1e6, time.time() - t0), flush=True)
out, why, sec, peak = run_sing(text, timeout=1800)
bad = [l for l in out.splitlines() if 'error' in l.lower() or l.startswith('   ?') or l.startswith('? ')]
keys = [l for l in out.splitlines() if l.split(' ')[0] in ('PIVOT_OK', 'PROP_OK', 'IDENTITY_OK', 'SIZE_S', 'BAD', 'NOT')]
print('Singular: killed %s, %.1fs, %d MB; error lines: %d %s' % (why, sec, peak, len(bad), bad[:3]))
print('\n'.join(keys))
verdict = (why is None and not bad and 'PIVOT_OK 1' in keys and 'PROP_OK 1' in keys and 'IDENTITY_OK 1' in keys)
print('VERDICT (fault injection %s): certificate %s' % (FAULT, 'VERIFIED' if verdict else 'NOT verified'))
