# Last updated 2026-11-23 08:06 by the prior-art checker of M78 (Claude Opus 5.5)
"""M78 prior-art test 2: size of the Nullstellensatz certificate of the stage-11 face system at a fixed (r, z).

Off Gamma11 the face system (X41's 44 scaled affine rows in S, R2, R3, A, B; M75's r2lib) is inconsistent, so
1 = sum_i lambda_i f_i at that (r, z). The certificate element c + s0 lambda . N of the full ideal is the cheapest
ideal-level object that the generator-level leading systems miss (M75 REVIEW Verdict 9). This script measures, mod p
at random (r, z): the degree of the reduced Groebner basis computation and the degrees of Singular's lift cofactors.
usage: certificate.py p seed [timeout]
"""
import sys, os, random, subprocess, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M75'))
import r2lib

p, seed = int(sys.argv[1]), int(sys.argv[2])
timeout = float(sys.argv[3]) if len(sys.argv) > 3 else 600
rnd = random.Random(seed)
r0, z0 = rnd.randrange(1, p), rnd.randrange(1, p)
rows = r2lib.load(11)
X = ['S', 'R2', 'R3', 'A', 'B']
polys = []
for lab, f in rows:
    terms = {}
    for m, c in f.items():
        c = c * Fraction(r0) ** m[5] * Fraction(z0) ** m[6]
        cm = c.numerator * pow(c.denominator, -1, p) % p
        terms[m[:5]] = (terms.get(m[:5], 0) + cm) % p
    s = '+'.join('%d%s' % (c, ''.join('*%s^%d' % (X[i], e) for i, e in enumerate(m) if e)) for m, c in terms.items() if c)
    if s:
        polys.append(s)
scr = os.path.join(ROOT, 'swarm', 'M78', 'scratch')
os.makedirs(scr, exist_ok=True)
path = os.path.join(scr, 'cert_p%d_s%d.sing' % (p, seed))
with open(path, 'w') as fh:
    fh.write('ring R = %d, (%s), dp;\noption(redSB);\n' % (p, ','.join(X)))
    fh.write('ideal I = %s;\n' % ',\n'.join(polys))
    fh.write('int t0 = timer;\nideal G = std(I);\nprint("std: " + string(size(G)) + " elements, maxdeg " + '
             'string(maxdeg1(G)) + ", unit " + string(G[1] == 1));\n')
    fh.write('matrix T = lift(I, ideal(1));\nint md = 0; int i; int nz = 0;\n'
             'for (i = 1; i <= nrows(T); i++) { if (T[i,1] != 0) { nz++; if (deg(T[i,1]) > md) { md = deg(T[i,1]); } } }\n'
             'print("lift: " + string(nz) + " nonzero cofactors, max degree " + string(md) + ", max terms " + '
             'string(0));\nint mt = 0; for (i = 1; i <= nrows(T); i++) { if (size(T[i,1]) > mt) { mt = size(T[i,1]); } }\n'
             'print("lift: max terms per cofactor " + string(mt));\n'
             'poly chk = 0; for (i = 1; i <= nrows(T); i++) { chk = chk + T[i,1] * I[i]; }\n'
             'print("check sum lambda_i f_i == 1: " + string(chk == 1));\nquit;\n')
t0 = time.time()
try:
    out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=timeout).stdout
except subprocess.TimeoutExpired:
    out = 'NO ANSWER (timeout %.0f s)' % timeout
print('p=%d (r, z) = (%d, %d) mod p; %d rows; %.1fs' % (p, r0, z0, len(polys), time.time() - t0))
print(out.strip())
