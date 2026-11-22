"""Referee of M73: the two stage-9 jet-count mismatches of T3 (census vdim 536 / 534 against M40's 535 / 533 jets at
(29, 33, 50) mod 71 and (45, 52, 8) mod 107). At each point:
  CORE10 (core[0..4], m46lib, sha256-pinned): vdim of std (Singular) and the number of DISTINCT points = degree of the
  squarefree part of the characteristic polynomial of a random linear form T on k[x]/I (multiplication matrix from
  Singular, charpoly by python-flint; T separates the distinct points iff that charpoly's squarefree part and the
  minimal polynomial agree; checked with two forms);
  M40's model (reduced even system Rd['inv'] in Rd['ev'], as in M73's t3_triples.py): vdim with multiplicity by msolve
  -g 1 (qslib), and the distinct points by msolve's parametrisation (m40_point.solve_points).
Control: a point where census and M40 agree, (13, 28, 6) mod 31 (536 / 536).
usage (from the root of a scratch copy): ref_mismatch.py p h g s [p h g s ...]
Last updated 2026-11-22 15:50 by the referee of M73 (Claude Opus 5.5)"""
import sys, os, subprocess, random, time
from fractions import Fraction
ROOT = os.getcwd()
for d in ('M46', 'M40'):
    sys.path.insert(0, os.path.join(ROOT, 'swarm', d))
sys.path.insert(0, ROOT)
import m46lib
import m40_point as mp
import m40_red
from m40_engine import Model
from flint import nmod_mpoly_ctx, nmod_mat, nmod_poly, Ordering
from qslib.msolve import write_input, run_msolve, UNIT

TMP = os.environ.get('M73_TMP', '/tmp')
core = m46lib.load_core('stage10')
X = list(m46lib.X)


def core10_counts(p, pt, seeds=(1, 2)):
    C = nmod_mpoly_ctx.get(tuple(X), p, Ordering.degrevlex)

    def at(f):
        d = {}
        for e, v in f.items():
            c = sum(cc * pow(pt[0], k[0], p) * pow(pt[1], k[1], p) * pow(pt[2], k[2], p) for k, cc in v.items()) % p
            if c:
                d[tuple(e)] = c
        return C.from_dict(d)
    F = [at(core[j]) for j in range(5)]
    res = []
    for sd in seeds:
        rnd = random.Random(sd)
        lin = [rnd.randrange(1, p) for _ in X]
        T = ' + '.join('%d*%s' % (c, x) for c, x in zip(lin, X))
        Ls = ['ring r = %d, (%s), dp;' % (p, ','.join(X)), 'option(redSB);']
        for i, f in enumerate(F):
            Ls.append('poly f%d = %s;' % (i, str(f).replace('**', '^')))
        Ls += ['ideal G = std(ideal(f0,f1,f2,f3,f4));', 'print("VDIM " + string(vdim(G)));', 'ideal K = kbase(G);',
               'poly T = %s;' % T, 'matrix MT = coeffs(reduce(T*K, G), K);', 'int i; int j; string s;',
               'for (j = 1; j <= ncols(MT); j++) { s = ""; for (i = 1; i <= nrows(MT); i++) { s = s + string(MT[i, j]) + " "; } print("MT " + s); }',
               'quit;']
        r = subprocess.run(['Singular', '-q'], input='\n'.join(Ls), capture_output=True, text=True, timeout=3000)
        out = r.stdout.splitlines()
        vd = [int(l.split()[1]) for l in out if l.startswith('VDIM')][0]
        mt = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MT')]
        n = len(mt)
        M = nmod_mat(n, n, [mt[j][i] for i in range(n) for j in range(n)], p)
        cp = nmod_poly(M.charpoly().coeffs(), p)
        sqf = cp // cp.gcd(cp.derivative())
        res.append((vd, n, cp.degree(), sqf.degree(), [(f.degree(), e) for f, e in cp.factor()[1] if e > 1]))
    return res


def m40_counts(p, pt):
    M = Model(p, 9, verbose=False)
    B = M.build(Fraction(pt[0]), Fraction(pt[1]), Fraction(pt[2]), verbose=False, extra_vars=['zz'])
    Rd = m40_red.reduce_even(B, verbose=False)
    path = os.path.join(TMP, 'refmm_%d.ms' % os.getpid())
    info = write_input(path, list(Rd['inv']), p, variables=Rd['ev'])
    run = run_msolve(info.path, info.path + '.g1', timeout=900, mode='g1', threads=1)
    vd = None if not run.answer.ok else (0 if run.answer.status == UNIT else run.answer.vdim())
    st, orbits = mp.solve_points(list(Rd['inv']), Rd['ev'], p, path + '.sol.ms', threads=1)
    return vd, st, sum(o.deg for o in orbits), sorted([o.deg for o in orbits]), [(o.deg, o.mult) for o in orbits if o.mult > 1]


args = sys.argv[1:]
for k in range(0, len(args), 4):
    p = int(args[k]); pt = [int(x) % p for x in args[k + 1:k + 4]]
    t0 = time.time()
    c = core10_counts(p, pt)
    for vd, n, dcp, dsq, mult in c:
        print('(%d,%d,%d) mod %d CORE10: vdim %d (kbase %d), charpoly degree %d, squarefree part degree %d (distinct '
              'points if T separates), repeated factors (degree, multiplicity) %s (%.1fs)'
              % (pt[0], pt[1], pt[2], p, vd, n, dcp, dsq, mult, time.time() - t0), flush=True)
    vd, st, npts, degs, mults = m40_counts(p, pt)
    print('(%d,%d,%d) mod %d M40 model: msolve -g 1 vdim %s; parametrisation %s, %d distinct points, orbit degrees %s, '
          'factors of w with multiplicity > 1: %s (%.1fs)' % (pt[0], pt[1], pt[2], p, vd, st, npts, degs, mults,
                                                             time.time() - t0), flush=True)
