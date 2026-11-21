"""M64 prior-art check, test of a NON-diagonal uniform scaling of the parameters (U3 / I9, part (1)).

Background: M31's four degree-drop planes h0 = s0, 4h0 + 5g0 = 0, g0 = 2h0, 2h0 + s0 = 0 are in general position, so a
connected linear group acting on the parameter space and preserving the (AX)(i) problem acts by uniform scalings
(h0, g0, s0) -> t^w (h0, g0, s0). The exponent-lattice test (rawblocks.py) excludes such an action that is diagonal on
the unknowns; here any algebraic lift is tested. If t acts with integer weights and the lift is defined over F_p, the
stage-9 fibres over pt and over lambda pt (lambda = mu^w, mu in F_p) are F_p-isomorphic, so the factorisation patterns
(degrees and multiplicities) of the characteristic polynomial of a generic linear form T = nr2 + c ni2 on the fibre
coincide. Control: lambda = -1 (K55, an exact symmetry) must give the same pattern.
Stage-9 core of CORE10 (5 polynomials in s1v, s2v, nr2, nr3, ni2), Singular std at the point, flint charpoly/factor.
usage: swarm/sw run M64 swarm/M64/prior/scaling.py p npoints [seed]
Written 2026-11-21 by the brief writer of M64 (Claude Opus 5.5); the fibre code follows swarm/M63/e6_census.py.
"""
import sys, random, subprocess, time
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import nmod_mpoly_ctx, nmod_mat, nmod_poly

p = int(sys.argv[1])
npts = int(sys.argv[2])
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
core = m46lib.load_core('stage10')[:5]
X = m46lib.X
C = nmod_mpoly_ctx.get(X, p, 'degrevlex')
rnd = random.Random(seed)


def at(f, pt):
    d = {}
    for e, v in f.items():
        c = 0
        for a, cc in v.items():
            c = (c + cc * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p)) % p
        if c:
            d[tuple(e)] = c
    return C.from_dict(d)


def pattern(pt, cT):
    F = [at(f, pt) for f in core]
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
        return ('no vdim', r.stderr[-200:])
    n = vd[0]
    mt = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MT')]
    if len(mt) != n:
        return ('parse', n, len(mt))
    Mt = nmod_mat(n, n, [mt[j][i] for i in range(n) for j in range(n)], p)
    cp = Mt.charpoly()
    c0, fs = cp.factor()
    pat = {}
    for fct, e in fs:
        pat[(fct.degree(), e)] = pat.get((fct.degree(), e), 0) + 1
    return ('ok', n, tuple(sorted(pat.items())))


def show(res):
    if res[0] != 'ok':
        return str(res)
    n, pat = res[1], res[2]
    lin = sum(c for (d, e), c in pat if d == 1)
    nonred = sum(c for (d, e), c in pat if e > 1)
    return 'vdim %d, %d irreducible factors, %d linear (F_p-points), %d repeated; degrees %s' % (
        n, sum(c for _, c in pat), lin, nonred, [(d, e, c) for (d, e), c in pat][:12])


t0 = time.time()
for k in range(npts):
    pt = tuple(rnd.randrange(1, p) for _ in range(3))
    cT = rnd.randrange(2, p)
    mu = rnd.randrange(2, p - 1)
    lams = [('1', 1), ('-1 (K55 control)', p - 1), ('2', 2), ('3', 3), ('mu^60', pow(mu, 60, p)), ('mu^2', pow(mu, 2, p))]
    print('point %s, T = nr2 + %d ni2:' % (pt, cT), flush=True)
    base = None
    for name, lam in lams:
        q = tuple(lam * a % p for a in pt)
        res = pattern(q, cT)
        same = (base is not None and res[0] == 'ok' and base[0] == 'ok' and res[2] == base[2])
        if base is None:
            base = res
        print('   lambda = %-18s at %s: %s%s' % (name, q, show(res), '' if name == '1' else ('   SAME pattern' if same else '   DIFFERENT')),
              flush=True)
    print('   (%.0f s)' % (time.time() - t0), flush=True)
