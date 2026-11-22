# M72 prior-art copy of swarm/X38/prior/padedeg.py (unchanged apart from this line; run from the repository root)
# Last updated 2026-11-21 08:41 by the brief writer of X38 (Claude Opus 5.5)
"""Degree of the certificate denominator D(t) mod one prime, from a power series written by
`swarm/M53/cert_line.py series` (file <prefix>_<P>.npz): Pade of a random combination of the solution entries
(degree bound (N - margin)/2), then D(t) = den(t - t0), its factorisation mod P, and its roots in F_P.
usage: padedeg.py SERIES.npz [margin=12] [line "a0,a1;b0,b1;c0,c1" to print the guard roots] [--save D.txt]"""
import sys, random
import numpy as np
from flint import nmod_poly
sys.path.insert(0, 'swarm/M53')
from cert_line import ratrec_poly

save = None
if '--save' in sys.argv:
    i = sys.argv.index('--save'); save = sys.argv[i + 1]; del sys.argv[i:i + 2]
Z = np.load(sys.argv[1])
margin = int(sys.argv[2]) if len(sys.argv) > 2 else 12
P, t0, X = int(Z['P']), int(Z['t0']), Z['ser'].astype(np.int64)
N, n = X.shape
for seed in (5, 6):
    w = np.array([random.Random(seed).randrange(1, P) for _ in range(n)], dtype=np.int64)
    y = ((X @ (w >> 16)) % P * 65536 + (X @ (w & 0xFFFF)) % P) % P    # int64-exact: entries < 2^31, n < 2^15
    f = nmod_poly([int(c) for c in y], P)
    m = nmod_poly([0] * N + [1], P)
    num, den = ratrec_poly(f, m, P, (N - margin) // 2)
    ok = den.degree() >= 0 and num.degree() + den.degree() + margin <= N
    print('P %d N %d n %d seed %d: deg num %d, deg den %d, certain %s' % (P, N, n, seed, num.degree(), den.degree(), ok))
if not ok:
    sys.exit(0)
shift = nmod_poly([(-t0) % P, 1], P)
D = den.compose(shift)
D = D * pow(int(D.coeffs()[-1]), -1, P)
if save:
    open(save, 'w').write('P %d\n' % P + ' '.join(str(int(c)) for c in D.coeffs()) + '\n')
c, fac = D.factor()
degs = sorted((g.degree(), e) for g, e in fac)
print('D(t): degree %d; factor degrees (deg, mult): %s' % (D.degree(), degs[:60]))
lin = [g for g, e in fac if g.degree() == 1]
print('F_P roots of D:', sorted(int(-g.coeffs()[0]) % P for g in lin)[:40])
if len(sys.argv) > 3:
    a, b, cc = [tuple(int(x) for x in s.split(',')) for s in sys.argv[3].split(';')]
    for nm, (u0, u1) in zip(('h0', 'g0', 's0'), (a, b, cc)):
        if u1:
            r = (-u0) * pow(u1, -1, P) % P
            print('guard root %s = 0 at t = %d: D(t) = %d' % (nm, r, int(D(r))))
