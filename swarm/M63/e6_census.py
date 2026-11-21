"""M63 e6: does a single stage-10 function vanish somewhere on the stage-9 variety?  F_p census in CORE10.
For random parameter points (h0, g0, s0) in F_p^3 with h0 g0 s0 != 0: the five independent stage-10 functions
core[i], i in (8, 5, 9, 6, 17) (= the jet-side functionals l1, l2, l3, l4, l5: NOTES.md item 6), are written as
polynomials C_i(T) in a separating element T = nr2 + c ni2 of the stage-9 algebra (Singular: std, the matrix of
multiplication by T, normal forms; flint: powers of T); core[i] has a zero on V9 iff gcd(C_i, minpoly(T)) != 1.
Fibres where vdim != 536 or no T separates are listed and skipped.  A function that is a unit on the stage-9 cover up to parameter
factors has no hit; a function whose zero set dominates a hypersurface of the parameter space is hit at about 1/p of
the points.
usage: swarm/sw run M63 swarm/M63/e6_census.py p npoints [seed]
Last updated 2026-11-21 by M63 (Claude Fable 5.2)
"""
import sys, random, subprocess, time
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import nmod_mpoly_ctx, nmod_mat, nmod_poly

p = int(sys.argv[1])
npts = int(sys.argv[2])
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
core = m46lib.load_core('stage10')
X = m46lib.X
C = nmod_mpoly_ctx.get(X, p, 'degrevlex')
FUN = (8, 5, 9, 6, 17)
rnd = random.Random(seed)
pts = []
while len(pts) < npts:
    pt = tuple(rnd.randrange(1, p) for _ in range(3))
    if pt not in pts:
        pts.append(pt)


def at(f, pt):
    d = {}
    for e, v in f.items():
        c = 0
        for a, cc in v.items():
            c = (c + cc * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p)) % p
        if c:
            d[tuple(e)] = c
    return C.from_dict(d)


t0 = time.time()
hits = {i: [] for i in FUN}
allhits, skipped = [], []
done = 0
for pt in pts:
    F = [at(f, pt) for f in core]
    res = None
    for cT in (rnd.randrange(1, p), rnd.randrange(1, p), rnd.randrange(1, p)):
        Ls = ['ring r = %d, (%s), dp;' % (p, ','.join(X)), 'option(redSB);']
        for i in list(range(5)) + list(FUN):
            Ls.append('poly f%d = %s;' % (i, str(F[i]).replace('**', '^')))
        Ls += ['ideal G = std(ideal(f0,f1,f2,f3,f4));', 'int n = vdim(G);', 'print("VDIM " + string(n));',
               'if (n == 536) { ideal K = kbase(G); poly T = nr2 + %d*ni2; ideal TK = T*K;' % cT,
               'matrix MT = coeffs(reduce(TK, G), K);',
               'ideal S = 1,%s;' % ','.join('f%d' % i for i in FUN), 'matrix MS = coeffs(reduce(S, G), K);',
               'int i; int j; string s;',
               'for (j = 1; j <= ncols(MT); j++) { s = ""; for (i = 1; i <= nrows(MT); i++) { s = s + string(MT[i, j]) + " "; } print("MT " + s); }',
               'for (j = 1; j <= ncols(MS); j++) { s = ""; for (i = 1; i <= nrows(MS); i++) { s = s + string(MS[i, j]) + " "; } print("MS " + s); }',
               '}', 'quit;']
        r = subprocess.run(['Singular', '-q'], input='\n'.join(Ls), capture_output=True, text=True, timeout=600)
        out = r.stdout.splitlines()
        vd = [int(l.split()[1]) for l in out if l.startswith('VDIM')]
        if not vd or vd[0] != 536:
            res = ('vdim', vd[0] if vd else None)
            break
        mt = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MT')]
        ms = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MS')]
        n = 536
        if len(mt) != n or len(ms) != 6:
            res = ('parse', len(mt))
            break
        Mt = nmod_mat(n, n, [mt[j][i] for i in range(n) for j in range(n)], p)
        pw = [nmod_mat(n, 1, ms[0], p)]
        for k in range(n):
            pw.append(Mt * pw[-1])
        PW = nmod_mat(n, n, [int(pw[k][i, 0]) for i in range(n) for k in range(n)], p)
        if PW.rank() < n:
            res = ('T not separating', cT)
            continue
        sol = PW.solve(pw[n])
        mp_ = nmod_poly([(-int(sol[i, 0])) % p for i in range(n)] + [1], p)
        if mp_.gcd(mp_.derivative()).degree() > 0:
            res = ('not reduced', cT)
            break
        gds = []
        gall = mp_
        for k, i in enumerate(FUN):
            x = PW.solve(nmod_mat(n, 1, ms[k + 1], p))
            Ci = nmod_poly([int(x[j, 0]) for j in range(n)], p)
            gi = mp_.gcd(Ci)
            gds.append(gi.degree())
            gall = gall.gcd(Ci)
        res = ('ok', gds, gall.degree())
        break
    done += 1
    if res[0] != 'ok':
        skipped.append((pt, res))
        continue
    for i, dg in zip(FUN, res[1]):
        if dg > 0:
            hits[i].append((pt, dg))
    if res[2] > 0:
        allhits.append((pt, res[2]))
print('p = %d, %d random points with h0 g0 s0 != 0 (seed %d), %.0f s' % (p, npts, seed, time.time() - t0))
print('skipped fibres (vdim != 536, not reduced, or no separating T): %d: %s' % (len(skipped), skipped[:10]))
used = npts - len(skipped)
for i in FUN:
    print('core[%d]: zero somewhere on V9 at %d of %d points (point, number of zeros): %s' % (i, len(hits[i]), used, hits[i][:10]))
print('all five together (stage-10 jets): %s' % allhits)
print('expected number of hits per function if its zero set dominates a hypersurface: about %.1f' % (used / p))
