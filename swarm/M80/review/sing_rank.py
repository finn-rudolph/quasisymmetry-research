# Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5)
"""Referee: writes A_2 (M75's N, A2-Macaulay K = 2, the matrix of M76's Theorem B and M80's Lemma R) as a Singular
matrix over the parameter field Q(r, z) and computes its rank with Singular's rank() (a second engine for rho = 96,
an upper bound included: rank over the field Q(r, z)).  usage: sing_rank.py out.sing"""
import sys
sys.path.insert(0, 'swarm/M75')
import mac
c3, order, N = mac.build(11)
kidx = {k: i for i, k in enumerate(order)}; KM = 2
rows = []; dA = 0
for st, lab, row in N:
    ent = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            a, b, e = (int(t) for t in m); dA = max(dA, e)
            ent.setdefault((e, kidx[k]), []).append('(%s/%s)*r^%d*z^%d' % (int(c.p), int(c.q), a, b))
    rows.append(ent)
cols = sorted({(e + kA) * len(order) + c for kA in range(KM + 1) for ent in rows for (e, c) in ent})
ci = {c: i for i, c in enumerate(cols)}
out = open(sys.argv[1], 'w')
out.write('ring R = (0,r,z),(x),dp;\nmatrix M[%d][%d];\n' % (len(rows) * (KM + 1), len(cols)))
i = 0
for kA in range(KM + 1):
    for ent in rows:
        i += 1
        for (e, c), terms in ent.items():
            out.write('M[%d,%d] = %s;\n' % (i, ci[(e + kA) * len(order) + c] + 1, '+'.join(terms)))
out.write('int t = timer;\nprint("rank of A_2 over Q(r,z): " + string(rank(M)));\nprint("seconds: " + string(timer - t));\nquit;\n')
print('rows %d, nonempty columns %d' % (len(rows) * (KM + 1), len(cols)))
