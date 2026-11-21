"""M63 prior-art test (brief writer): (AX)(i), CORE10 at a parameter point mod p.
The stage-10 polynomials core[5..18] as functions on the stage-9 variety V9 = V(core[0..4]) (finite, vdim 536):
  - vdim, and whether I_9 is radical with a separating linear form (finduni: degree 536 and squarefree);
  - normal forms (NF) of core[5..18] modulo std(I_9) as vectors in A = k[w]/I_9 (w = s1v, s2v, nr2, nr3, ni2);
  - S = k-span of the NFs: rank, which NFs are 0, the linear relations among the non-zero ones;
  - dim(S cap B_d), B_d = span of NF(monomials of degree <= d in w), d = 0..5 (a random 5-dim S meets B_d only
    when B_d is all of A);
  - vdim(I_9 + f) for each f (how many points of V9 each stage-10 function vanishes on).
Text for Singular written from python-flint (as swarm/M51/rank10.py); linear algebra in flint nmod_mat.
usage: swarm/sw run M63 swarm/M63/prior/span_i.py [--p 65521] [--pt 3,5,7] [--seed 1] [--dmax 5]
Last updated 2026-11-21 by the brief writer of M63 (Claude Opus 5.5)
"""
import argparse, itertools, random, subprocess, sys, os, time
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import nmod_mpoly_ctx, nmod_mat

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--pt', default='')
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--dmax', type=int, default=5)
A = ap.parse_args()
p = A.p
core = m46lib.load_core('stage10')
X = m46lib.X
C = nmod_mpoly_ctx.get(X, p, 'degrevlex')
random.seed(A.seed)
pt = [int(x) % p for x in A.pt.split(',')] if A.pt else [random.randrange(1, p) for _ in range(3)]


def at(f):
    d = {}
    for e, v in f.items():
        c = 0
        for a, cc in v.items():
            c = (c + cc * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p)) % p
        if c:
            d[tuple(e)] = c
    return C.from_dict(d)


F = [at(f) for f in core]
# degrees in w of each polynomial
print('point (h0,g0,s0) =', pt, 'p =', p)
print('deg_w:', [f.total_degree() for f in F])
mons = []
for d in range(A.dmax + 1):
    for e in itertools.combinations_with_replacement(range(5), d):
        mons.append('*'.join(X[i] for i in e) if e else '1')
nst = 14
L = ['ring r = %d, (%s), dp;' % (p, ','.join(X)), 'option(redSB);']
for i, f in enumerate(F):
    L.append('poly f%d = %s;' % (i, str(f).replace('**', '^')))
L += ['ideal I9 = f0,f1,f2,f3,f4;', 'ideal G = std(I9);', 'int n = vdim(G);', 'print("VDIM " + string(n));',
      'ideal K = kbase(G);']
# radicality: separating random linear form via a ring map, finduni
co = [random.randrange(1, p) for _ in range(4)]
L += ['ring r2 = %d, (%s,t), dp;' % (p, ','.join(X[:4])),
      'map ph = r, %s, t - (%d*s1v + %d*s2v + %d*nr2 + %d*nr3);' % (','.join(X[:4]), *co),
      'ideal G2 = std(ph(G));', 'ideal U = finduni(G2);', 'poly u = U[5];',
      'print("UNI deg " + string(deg(u)) + " gcd(u,u\') deg " + string(deg(gcd(u, diff(u, t)))));',
      'setring r;']
L.append('ideal T = %s;' % ','.join(['f%d' % i for i in range(5, 19)] + mons))
L += ['matrix M = coeffs(reduce(T, G), K);', 'print("SHAPE " + string(nrows(M)) + " " + string(ncols(M)));',
      'int i; int j; string s;',
      'for (j = 1; j <= ncols(M); j++) { s = ""; for (i = 1; i <= nrows(M); i++) { s = s + string(M[i, j]) + " "; } '
      'print("COL " + s); }']
for i in range(5, 19):
    L.append('print("VZ %d " + string(vdim(std(G + f%d))));' % (i, i))
L.append('quit;')
t0 = time.time()
r = subprocess.run(['Singular', '-q'], input='\n'.join(L), capture_output=True, text=True, timeout=3000)
out = r.stdout.splitlines()
if r.returncode:
    print('SINGULAR rc', r.returncode, r.stderr[-500:])
for l in out:
    if l.startswith(('VDIM', 'UNI', 'SHAPE')):
        print(l)
cols = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('COL')]
n = len(cols[0])
print('singular %.1f s; columns %d of length %d' % (time.time() - t0, len(cols), n))
vz = [l for l in out if l.startswith('VZ')]
print('vdim(I9 + f_i):', ' '.join('%s:%s' % (l.split()[1], l.split()[2]) for l in vz))


def rank(cs):
    if not cs:
        return 0
    return nmod_mat([[c[i] for c in cs] for i in range(n)], p).rank()


S = cols[:nst]
zero = [5 + i for i, c in enumerate(S) if not any(c)]
nz = [i for i, c in enumerate(S) if any(c)]
print('NF zero (in I_9 at this point):', zero)
print('rank of all 14 NFs:', rank(S), '; non-zero ones', [5 + i for i in nz])
# relations among the non-zero NFs: kernel of the n x k matrix
Mnz = nmod_mat([[S[j][i] for j in nz] for i in range(n)], p)
rk = Mnz.rank()
# kernel via rref of the transpose's complement: solve with flint (nullspace)
ker, dk = Mnz.nullspace()
rels = []
for c in range(dk):
    v = [int(ker[i, c]) for i in range(len(nz))]
    piv = next(i for i in range(len(v)) if v[i])
    inv = pow(v[piv], p - 2, p)
    v = [(x * inv) % p for x in v]
    v = [x if x <= p // 2 else x - p for x in v]
    rels.append({5 + nz[i]: v[i] for i in range(len(v)) if v[i]})
print('relations among non-zero NFs (constants mod p, normalised):', rels)
# intersections with B_d
off = nst
cnt = 0
for d in range(A.dmax + 1):
    nd = len(list(itertools.combinations_with_replacement(range(5), d)))
    cnt += nd
    Bd = cols[off:off + cnt]
    rb = rank(Bd)
    rs = rank(S)
    rsb = rank(S + Bd)
    print('d=%d: dim B_d = %d (monomials %d); dim S = %d; dim(S cap B_d) = %d' % (d, rb, cnt, rs, rs + rb - rsb))
    # which single NFs lie in B_d
    inside = [5 + i for i in nz if rank([S[i]] + Bd) == rb]
    if inside:
        print('   NFs inside B_%d: %s' % (d, inside))
