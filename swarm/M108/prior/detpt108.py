"""M108 prior-art check: det M of a circuit's square system at given points of its line, mod p.
Last updated 2026-11-27 10:44 by the prior-art check of M108 (Claude Opus 5.5)

usage: swarm/sw run M108 swarm/M108/prior/detpt108.py DIR P t1 [t2 ...]   (t: integers or fractions a/b)
"""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M55'))
import cert_line as cl
from flint import nmod_mat
d, P = sys.argv[1], int(sys.argv[2])
S, polys, st, piv_unk, ent, one, n = cl.load_struct(os.path.join(d, 'system.json'), os.path.join(d, 'struct.json'))
coef = [(r, c, {k: cl.mod_coef(v, P) for k, v in tp.items()}) for r, c, tp in ent]
for arg in sys.argv[3:]:
    a, b = (int(v) for v in arg.split('/')) if '/' in arg else (int(arg), 1)
    t = a * pow(b, -1, P) % P
    A = nmod_mat(n, n, P)
    acc = {}
    for r, c, tp in coef:
        acc[(r, c)] = (acc.get((r, c), 0) + sum(q * pow(t, k, P) for k, q in tp.items())) % P
    for (r, c), v in acc.items():
        if v:
            A[r, c] = v
    print('%s: t = %s mod %d: det M = %d, rank %d of %d' % (d, arg, P, int(A.det()), A.rank(), n), flush=True)
