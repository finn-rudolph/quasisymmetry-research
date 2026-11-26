"""M94 prior-art check, first test (b): the stage-9 cover of CORE10 and its five informative stage-10 rows at the edge
g0 -> 0, at ONE (h0, s0), mod p, at the ideal level (Singular).

Over the line (h0, s0) fixed, g0 free: I = <core[0..4]> in F_p[s1v, s2v, nr2, nr3, ni2, g0]; S = I : g0^infinity
(the part of the cover over g0 != 0); J = S + <g0> (the flat limit of the cover at g0 = 0, i.e. the limits of the
sheets that stay bounded as g0 -> 0). Reports: dim and vdim of S + <g0 - c> (generic fibre, c random) and of J (the
bounded limits; 536 - vdim(J) sheets escape to infinity); the naive fibre I + <g0> (dim, vdim); for each informative
row r (core[8], core[5], core[9], core[6], core[17]) the largest k <= 3 with r in S + <g0^k> (the order of r in g0
along every bounded branch, as an ideal statement), and whether r has a zero on V(J) (vdim of J + <r>).
CLAIM mod p at one (h0, s0). Usage: g0_limit.py H0 S0 [P] [TIMEOUT]   (H0, S0 integers or a/b)
"""
import sys, os, time
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M81'))
import c10
from qslib import singular

P = int(sys.argv[3]) if len(sys.argv) > 3 else 65521
TMO = float(sys.argv[4]) if len(sys.argv) > 4 else 1500
h0 = Fraction(sys.argv[1]); s0 = Fraction(sys.argv[2])
X = ('s1v', 's2v', 'nr2', 'nr3', 'ni2', 'g0')
INFO = (8, 5, 9, 6, 17)


def modp(fr):
    return fr.numerator * pow(fr.denominator, -1, P) % P


def subst(poly):
    d = {}
    for e, c in poly.items():
        cc = c * modp(h0) ** e[5] * modp(s0) ** e[7] % P
        k = e[:5] + (e[6],)
        d[k] = (d.get(k, 0) + cc) % P
    return {k: v for k, v in d.items() if v}


core = c10.load_core()
polys = {j: subst(core[j]) for j in list(range(5)) + list(INFO)}
lines = ['LIB "elim.lib";', 'option(redSB);', singular.ring(P, X, 'dp')]
lines.append(singular.ideal([polys[j] for j in range(5)], X, char=P, name='I'))
for j in INFO:
    lines.append('poly r%d = %s;' % (j, singular.poly(polys[j], X, char=P)))
lines += [
    'ideal I0 = std(I + ideal(g0));',
    singular.emit('naive_dim', 'dim(I0)'),
    singular.emit('naive_vdim', 'vdim(I0)'),
    'def SS = sat(I, ideal(g0));',
    'ideal S; if (typeof(SS) == "list") { S = SS[1]; } else { S = SS; }',
    'S = std(S);',
    singular.emit('S_dim', 'dim(S)'),
    'ideal Gc = std(S + ideal(g0 - 12345));',
    singular.emit('generic_dim', 'dim(Gc)'),
    singular.emit('generic_vdim', 'vdim(Gc)'),
    'ideal J = std(S + ideal(g0));',
    singular.emit('J_dim', 'dim(J)'),
    singular.emit('J_vdim', 'vdim(J)'),
]
for j in INFO:
    lines += [
        'int o%d = 0; int kk;' % j,
        'for (kk = 1; kk <= 3; kk++) { if (reduce(r%d, std(S + ideal(g0^kk))) == 0) { o%d = kk; } else { break; } }'
        % (j, j),
        singular.emit('order_r%d' % j, 'o%d' % j),
        singular.emit('vdimJ_r%d' % j, 'vdim(std(J + ideal(r%d)))' % j),
    ]
script = '\n'.join(lines)
t0 = time.time()
LOG = os.environ.get('G0_LOG')
R = singular.run(script, timeout=TMO, max_rss_gb=2.6, log_path=LOG)
print('# g0_limit: (h0, s0) = (%s, %s) mod %d; Singular ok=%s, %.1f s, peak rss %s kB, Singular %s' % (h0, s0, P, R.ok, time.time() - t0, R.peak_rss_kb, R.version))
for k, v in R.raw_values.items():
    print('  %-14s %s' % (k, v))
if not R.ok:
    print('# NOT OK:', R.reason, R.killed, 'peak rss kb', R.peak_rss_kb)
    sys.exit(3)
