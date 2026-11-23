# M82 prior-art copy of swarm/M72/prior/padedeg72.py (= swarm/X38/prior/padedeg.py) with the projection bug fixed:
# padedeg.py re-created random.Random(seed) for every entry, so its weight vector was constant (X38 REVIEW verdict 3);
# here each seed draws an independent random weight vector, three seeds, and the lcm of the three denominators is
# reported (a Pade denominator of one projection divides the common denominator D of the canonical solution).
# Last updated 2026-11-23 17:15 by the prior-art checker of M82 (Claude Opus 5.5)
"""usage (repository root): padedeg82.py SERIES.npz [margin=12] [--save D.txt] [--const]   (--const: also the old
constant projection, for comparison with M72's numbers)"""
import sys, random
import numpy as np
from flint import nmod_poly
sys.path.insert(0, 'swarm/M53')
from cert_line import ratrec_poly

save = None
if '--save' in sys.argv:
    i = sys.argv.index('--save'); save = sys.argv[i + 1]; del sys.argv[i:i + 2]
const = '--const' in sys.argv
if const:
    sys.argv.remove('--const')
Z = np.load(sys.argv[1])
margin = int(sys.argv[2]) if len(sys.argv) > 2 else 12
P, t0, X = int(Z['P']), int(Z['t0']), Z['ser'].astype(np.int64)
N, n = X.shape
m = nmod_poly([0] * N + [1], P)
dens, allok = [], True
runs = [('rand', s) for s in (5, 6, 7)] + ([('const', 5)] if const else [])
for kind, seed in runs:
    if kind == 'rand':
        rng = random.Random(seed)
        w = np.array([rng.randrange(1, P) for _ in range(n)], dtype=np.int64)
    else:
        w = np.array([random.Random(seed).randrange(1, P) for _ in range(n)], dtype=np.int64)
    y = ((X @ (w >> 16)) % P * 65536 + (X @ (w & 0xFFFF)) % P) % P    # int64-exact: entries < 2^31, n < 2^15
    f = nmod_poly([int(c) for c in y], P)
    num, den = ratrec_poly(f, m, P, (N - margin) // 2)
    ok = den.degree() >= 0 and num.degree() + den.degree() + margin <= N
    print('P %d N %d n %d %s seed %d: deg num %d, deg den %d, certain %s' % (P, N, n, kind, seed, num.degree(),
          den.degree(), ok), flush=True)
    if kind == 'rand':
        allok = allok and ok
        dens.append(den)
if not allok:
    print('NOT CERTAIN: more series coefficients needed (N > 2 deg D + margin)')
    sys.exit(0)
L = dens[0]
for d in dens[1:]:
    L = L * d // L.gcd(d)
print('lcm of the three denominators: degree %d' % L.degree())
shift = nmod_poly([(-t0) % P, 1], P)
D = L.compose(shift)
D = D * pow(int(D.coeffs()[-1]), -1, P)
if save:
    open(save, 'w').write('P %d\n' % P + ' '.join(str(int(c)) for c in D.coeffs()) + '\n')
c, fac = D.factor()
degs = sorted((g.degree(), e) for g, e in fac)
print('D(t): degree %d; factor degrees (deg, mult): %s' % (D.degree(), degs[:60]))
lin = [g for g, e in fac if g.degree() == 1]
print('F_P roots of D:', sorted(int(-g.coeffs()[0]) % P for g in lin)[:40])
