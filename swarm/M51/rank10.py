"""M51: at random parameter points mod p, the rank of (subsets of) the 14 stage-10 polynomials of CORE10 modulo the
stage-9 ideal I_9 (Singular std / reduce / coeffs over kbase). Text for Singular written here from python-flint.

usage: swarm/sw run M51 swarm/M51/rank10.py [--p 65521] [--npts 2] [--subsets "14,13,7,8,11;..."]
"""
import argparse, random, subprocess, sys
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import nmod_mpoly_ctx

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--npts', type=int, default=2)
ap.add_argument('--subsets', default='')
ap.add_argument('--seed', type=int, default=1)
A = ap.parse_args()
p = A.p
core = m46lib.load_core('stage10')
X = m46lib.X
C = nmod_mpoly_ctx.get(X, p, 'degrevlex')
random.seed(A.seed)


def at(f, pt):
    d = {}
    for e, v in f.items():
        c = 0
        for a, cc in v.items():
            c = (c + cc * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p)) % p
        if c:
            d[tuple(e)] = c
    return C.from_dict(d)


subsets = [[int(x) for x in s.split(',')] for s in A.subsets.split(';') if s]
for k in range(A.npts):
    pt = [random.randrange(1, p) for _ in range(3)]
    F = [at(f, pt) for f in core]
    lines = ['ring r = %d, (%s), dp;' % (p, ','.join(X)), 'option(redSB);']
    for i, f in enumerate(F):
        lines.append('poly f%d = %s;' % (i, str(f).replace('**', '^')))
    lines.append('ideal I9 = f0,f1,f2,f3,f4;')
    lines.append('ideal G = std(I9);')
    lines.append('print("VDIM " + string(vdim(G)));')
    lines.append('ideal K = kbase(G);')
    allsets = [list(range(5, 19))] + subsets
    for j, S in enumerate(allsets):
        lines.append('ideal T%d = %s;' % (j, ','.join('f%d' % i for i in S)))
        lines.append('matrix M%d = coeffs(reduce(T%d, G), K);' % (j, j))
        lines.append('print("RANK %d " + string(rank(M%d)));' % (j, j))
    lines.append('quit;')
    r = subprocess.run(['Singular', '-q'], input='\n'.join(lines), capture_output=True, text=True, timeout=600)
    out = [l for l in r.stdout.splitlines() if l.startswith(('VDIM', 'RANK'))]
    print('point', pt, out, r.stderr[-200:] if r.returncode else '')
    for j, S in enumerate(allsets):
        print('   set %d = %s' % (j, S))
