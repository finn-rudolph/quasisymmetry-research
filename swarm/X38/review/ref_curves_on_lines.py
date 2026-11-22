# Last updated 2026-11-21 20:37 by the referee of X38 (Claude Opus 5.5)
"""Are the cluster's six bivariate curves D(g, s) what the line generator writes?

For each copied D.npz (work/cluster_copy/P/ORDER/D.npz, hash-checked against sha256.txt) and each line
denominator the lane computed LOCALLY before the campaign (runs/D_*.txt, X38's probe.py; Pade + full-line identity,
logs runs/*_verify.txt), check D(g(t), s(t)) = c * D_line(t) with one constant c != 0 at K distinct t, where
K exceeds both degrees: then the two polynomials in t are proportional (exact, not a sample).
Lines on h0 = 3: comparison line (g, s) = (-7 + 2t, 2 + 11t); horizontal s = 2 (g = t); vertical g = -7 (s = t).
Usage (repository root): python swarm/X38/review/ref_curves_on_lines.py
"""
import hashlib
import numpy as np

BASE = 'swarm/X38/work/cluster_copy'
CMP = ((-7, 2), (2, 11))
JOBS = [  # (P, order, line denominator file, line (g0, g1), (s0, s1))
    (2147483647, 'degasc', 'swarm/X38/runs/D_l11_best_degasc.txt', CMP),
    (2147483647, 'degasc_rev', 'swarm/X38/runs/D_l11_best_degasc_rev.txt', CMP),
    (2147483647, 'degasc_r7', 'swarm/X38/runs/D_l11_third.txt', CMP),
    (2147483629, 'degasc', 'swarm/X38/runs/D_l11_p2_degasc.txt', CMP),
    (2147483629, 'degasc_rev', 'swarm/X38/runs/D_l11_p2_degasc_rev.txt', CMP),
    (2147483629, 'degasc_r7', 'swarm/X38/review/D_line_p2_degasc_r7.txt', CMP),   # computed by the referee
    (2147483647, 'degasc', 'swarm/X38/runs/D_l11_g.txt', ((0, 1), (2, 0))),
    (2147483647, 'degasc', 'swarm/X38/runs/D_l11_s.txt', ((-7, 0), (0, 1))),
]
import sys
if len(sys.argv) > 1:                                 # optional filter: P ORDER
    JOBS = [j for j in JOBS if j[0] == int(sys.argv[1]) and j[1] == sys.argv[2]]
want = dict(reversed(l.split()) for l in open(BASE + '/sha256.txt') if l.strip())


def load_line(path, P):
    ls = open(path).read().splitlines()
    if ls[0].startswith('Last updated'):
        ls = ls[1:]
    assert ls[0] == 'P %d' % P
    return [int(c) for c in ls[1].split()]


def horner(coeffs, x, P):          # vectorised over x (int64 array), coeffs low to high
    acc = np.zeros_like(x)
    for c in reversed(coeffs):
        acc = (acc * x + c) % P
    return acc


for P, order, dfile, ((g0, g1), (s0, s1)) in JOBS:
    path = '%s/%d/%s/D.npz' % (BASE, P, order)
    assert hashlib.sha256(open(path, 'rb').read()).hexdigest() == want['%d/%s/D.npz' % (P, order)]
    D = np.load(path)['D'].astype(np.int64)         # D[i, j] = coefficient of g^i s^j
    line = load_line(dfile, P)
    K = max(D.shape[0] + D.shape[1], len(line)) + 50  # > total degree of D and > deg D_line
    t = np.arange(1, K + 1, dtype=np.int64)
    gv, sv = (g0 + g1 * t) % P, (s0 + s1 * t) % P
    inner = np.zeros((D.shape[0], K), dtype=np.int64)  # inner[i, k] = sum_j D[i, j] s_k^j
    for j in range(D.shape[1] - 1, -1, -1):
        inner = (inner * sv[None, :] + D[:, j][:, None]) % P
    val = np.zeros(K, dtype=np.int64)
    for i in range(D.shape[0] - 1, -1, -1):
        val = (val * gv + inner[i]) % P
    lv = horner(line, t, P)
    k0 = int(np.argmax(lv != 0))
    c = int(val[k0]) * pow(int(lv[k0]), -1, P) % P
    ok = bool(c) and bool(np.all((lv * c - val) % P == 0))
    print('P %d %-10s vs %-36s points %d  proportional %s  (deg line %d, D bidegree %s)'
          % (P, order, dfile.split('/')[-1], K, ok, len(line) - 1, (D.shape[0] - 1, D.shape[1] - 1)), flush=True)
    assert ok
print('ALL PROPORTIONAL')
