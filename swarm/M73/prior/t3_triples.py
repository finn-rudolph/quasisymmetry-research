"""M73 prior-art check, test 3 (where stage 10 comes closest): are the jets where three of the four
constant-coefficient stage-10 functionals vanish (M67's census triple hits, fact 09dced9c) on E_T or on H?
At each point: CORE10 (core[0..4] + core[5] + core[8] + core[6] for tripA, + core[9] for tripB; msolve through qslib)
gives the triple jet and its (nr2, ni2); M40's engine (m40_slice.orbit_record, unchanged: rank C, rank M,
dim Pi = 2 - (rank M - rank C), v in Pi) is evaluated at the M40 orbit with the same nr2 = q/2, ni2 = -r/2.
A jet is on H if dim Pi > 0 and on E_T if moreover v is in Pi (M40, M70).
Controls: the two known E_T jets ('ET' with nr2, ni2 given) must come out on E_T.
usage (from the root of a scratch copy of the repository): t3_triples.py p h g s KIND [nr2 ni2] [p h g s KIND ...]
  KIND: A (tripA), B (tripB), P (pair; the CORE10 system then has finitely many points only if the pair is isolated),
        ET (nr2 ni2 given)
Last updated 2026-11-22 15:36 by the prior-art checker of M73 (Claude Opus 5.5)
"""
import sys, os, time
from fractions import Fraction
ROOT = os.getcwd()
for d in ('M46', 'M40'):
    sys.path.insert(0, os.path.join(ROOT, 'swarm', d))
sys.path.insert(0, ROOT)
import m46lib
import m40_point as mp
import m40_slice, m40_red
from m40_engine import Model, modp
from flint import nmod_mpoly_ctx, Ordering

TMP = os.environ.get('M73_TMP', '/tmp')
m40_slice.RUNS = TMP
core = m46lib.load_core('stage10')
X = list(m46lib.X)
EXTRA = {'A': [5, 8, 6], 'B': [5, 8, 9], 'P': [5, 8]}
models = {}


def core10_points(p, h, g, s, rows, fixed=None):
    C = nmod_mpoly_ctx.get(tuple(X), p, Ordering.degrevlex)
    G = dict(zip(X, C.gens()))

    def at(f):
        d = {}
        for e, v in f.items():
            c = sum(cc * pow(h, k[0], p) * pow(g, k[1], p) * pow(s, k[2], p) for k, cc in v.items()) % p
            if c:
                d[tuple(e)] = c
        return C.from_dict(d)
    polys = [at(core[j]) for j in list(range(5)) + rows]
    if fixed:
        polys += [G['nr2'] - fixed[0], G['ni2'] - fixed[1]]
    st, orbits = mp.solve_points(polys, X, p, os.path.join(TMP, 'm73t3_%d.ms' % os.getpid()), threads=1)
    return st, orbits


args = sys.argv[1:]
k = 0
while k < len(args):
    p, h, g, s = [int(x) for x in args[k:k + 4]]; kind = args[k + 4]; k += 5
    fixed = None
    if kind == 'ET':
        fixed = (int(args[k]) % p, int(args[k + 1]) % p); k += 2
    t0 = time.time()
    st, obs = core10_points(p, h % p, g % p, s % p, EXTRA.get(kind, []), fixed)
    pts = [(int(str(o.coords['nr2'])) % p, int(str(o.coords['ni2'])) % p) for o in obs if o.deg == 1]
    nonrat = [o.deg for o in obs if o.deg > 1]
    if p not in models:
        models.clear()                    # one model at a time (3 GB cap)
        models[p] = Model(p, 9, verbose=False)
    M = models[p]
    B = M.build(Fraction(h), Fraction(g), Fraction(s), verbose=False, extra_vars=['zz'])
    Rd = m40_red.reduce_even(B, verbose=False)
    q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
    r = 2 * m40_red.compose(B['extras']['u1_200'], Rd['esub'])
    st9, orbits = mp.solve_points(list(Rd['inv']), Rd['ev'], p, os.path.join(TMP, 'm73t3m_%d.ms' % os.getpid()), threads=1)
    names = B['names']
    out = []
    nH = 0
    for ob in orbits:
        if ob.coords is None:
            continue
        K = ob.K
        vals = mp.full_point(B, Rd, ob.coords, K)
        rec = m40_slice.orbit_record(M, B, Rd, ob, h, g, s)
        if rec['dpi'] > 0:
            nH += ob.deg
        if ob.deg == 1:
            qq = mp.eval_poly(q, names, {**vals, 'zz': K(0)}, K)
            rr = mp.eval_poly(r, names, {**vals, 'zz': K(0)}, K)
            key = (int(str(qq * K(pow(2, -1, p)))) % p, int(str(-rr * K(pow(2, -1, p)))) % p)
            if key in pts:
                out.append((key, rec['dpi'], rec['vin'], rec['rC'], rec['rM']))
    print('(%d,%d,%d) mod %d %s: CORE10 %s, rational jets %s%s; M40: %s, %d jets with multiplicity (%d without), '
          '%d on H; the %s jet(s) (nr2, ni2, dim Pi, v in Pi, rank C, rank M): %s (%.1fs)'
          % (h, g, s, p, kind, st, pts, (' (+ orbits of degree %s)' % nonrat) if nonrat else '', st9,
             sum(o.deg * o.mult for o in orbits), sum(o.deg for o in orbits), nH, kind, out, time.time() - t0),
          flush=True)
