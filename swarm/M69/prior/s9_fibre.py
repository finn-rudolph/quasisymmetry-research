"""M69 prior-art test, part 3: is X38's conic (or its extension Fq = 48 g s - (g - 8h)(g + 14h)) in the degenerate-
fibre or branch locus of the stage-9 cover (U8)?  At F_p-points: CORE10's stage-9 rows core[0..4] (s1v, s2v, nr2,
nr3, ni2), Singular std -> vdim; if 536, the minimal polynomial of a random T = nr2 + c ni2 on the quotient algebra
(multiplication matrix, as M63's e6_census.py); squarefree of degree 536 => 536 distinct reduced points (no branch
point); a non-squarefree minpoly for three random c => non-reduced fibre (branch locus) or no separating T.
Point sets: on F (h0 = 3), on Fq at h0 = 1, 5 and random h0, off F at h0 = 3, random points.
usage: python swarm/M69/prior/s9_fibre.py p npts seed
Last updated 2026-11-22 10:49 by the M69 prior-art check (Claude Opus 5.5)
"""
import sys, random, subprocess, time, collections
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import nmod_mpoly_ctx, nmod_mat, nmod_poly

p, npts, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
core = m46lib.load_core('stage10')
X = m46lib.X
C = nmod_mpoly_ctx.get(X, p, 'degrevlex')
rnd = random.Random(seed)
inv = lambda x: pow(x % p, p - 2, p)


def at(f, pt):
    d = {}
    for e, v in f.items():
        c = 0
        for a, cc in v.items():
            c = (c + cc * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p)) % p
        if c:
            d[tuple(e)] = c
    return C.from_dict(d)


def fibre(pt):
    F = [at(core[i], pt) for i in range(5)]
    for cT in (rnd.randrange(1, p), rnd.randrange(1, p), rnd.randrange(1, p)):
        Ls = ['ring r = %d, (%s), dp;' % (p, ','.join(X)), 'option(redSB);']
        for i in range(5):
            Ls.append('poly f%d = %s;' % (i, str(F[i]).replace('**', '^')))
        Ls += ['ideal G = std(ideal(f0,f1,f2,f3,f4));', 'int n = vdim(G);', 'print("VDIM " + string(n));',
               'if (n > 0) { ideal K = kbase(G); poly T = nr2 + %d*ni2; ideal TK = T*K;' % cT,
               'matrix MT = coeffs(reduce(TK, G), K);', 'int i; int j; string s;',
               'for (j = 1; j <= ncols(MT); j++) { s = ""; for (i = 1; i <= nrows(MT); i++) { s = s + string(MT[i, j]) + " "; } print("MT " + s); }',
               '}', 'quit;']
        r = subprocess.run(['Singular', '-q'], input='\n'.join(Ls), capture_output=True, text=True, timeout=900)
        out = r.stdout.splitlines()
        vd = [int(l.split()[1]) for l in out if l.startswith('VDIM')]
        if not vd:
            return ('no vdim', r.stderr[:100])
        n = vd[0]
        if n <= 0:
            return ('vdim', n)
        mt = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MT')]
        if len(mt) != n:
            return ('parse', len(mt))
        Mt = nmod_mat(n, n, [mt[j][i] for i in range(n) for j in range(n)], p)
        cp = Mt.charpoly()
        sq = cp.gcd(cp.derivative()).degree() == 0
        if sq:
            return ('vdim %d, reduced (squarefree charpoly of T)' % n,)
        last = 'vdim %d, charpoly of T not squarefree' % n
    # three T's with repeated eigenvalues: count distinct roots of the squarefree part as a hint
    return (last + ' for 3 random T (non-reduced fibre, or T not separating)',)


sets = collections.OrderedDict()
sets['on F (h0=3)'] = []
for k in range(npts):
    g = rnd.randrange(1, p)
    sets['on F (h0=3)'].append((3, g, (g - 24) * (g + 42) * inv(48 * g) % p))
sets['on Fq (h0=1,5,random)'] = []
for k in range(npts):
    h = (1, 5, rnd.randrange(1, p))[k % 3]
    g = rnd.randrange(1, p)
    sets['on Fq (h0=1,5,random)'].append((h, g, (g - 8 * h) * (g + 14 * h) * inv(48 * g) % p))
sets['off F (h0=3)'] = [(3, rnd.randrange(1, p), rnd.randrange(1, p)) for k in range(npts)]
sets['random'] = [tuple(rnd.randrange(1, p) for _ in range(3)) for k in range(npts)]
t0 = time.time()
print('M69 s9_fibre p = %d, %d points per set, seed %d, %s' % (p, npts, seed, time.strftime('%Y-%m-%d %H:%M')), flush=True)
for name, pts in sets.items():
    hist = collections.Counter()
    for pt in pts:
        if pt[1] == 0 or pt[2] == 0:
            continue
        res = fibre(pt)
        hist[res[0]] += 1
        print('  %-22s %s -> %s' % (name, pt, res), flush=True)
    print('SUMMARY %-22s %s' % (name, dict(hist)), flush=True)
print('[%.0fs] END' % (time.time() - t0))
