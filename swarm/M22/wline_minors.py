"""M22 route 4, parametric, by linear algebra.  After the pseudo-elimination the W-line core is a polynomial system
in a few kernel coordinates with coefficients in F_p[parameters].  Treat the monomials in the kernel coordinates
as unknowns: the system  A(par) m = 0  (m = vector of monomials, including 1) has a solution with m_1 = 1 only if
rank A(par) < #monomials.  The gcd of the maximal minors of A (computed here from many random maximal minors) is a
polynomial in the parameters whose zero set contains the exceptional parameter set.
Usage: swarm/sw run M22 swarm/M22/wline_minors.py --stage 9 --pars 1,1,1,1,1 --free h,r --prime 32003"""
import argparse, json, sys, time, random
from pathlib import Path
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from parametric_model import ParametricModel
from wline_model import dyG_series
from core_param import pseudo_eliminate
from flint import nmod_mpoly_ctx, nmod_mat

ap = argparse.ArgumentParser()
ap.add_argument('--stage', type=int, default=9)
ap.add_argument('--pars', default='1,1,1,1,1')
ap.add_argument('--free', default='h,r')
ap.add_argument('--prime', type=int, default=32003)
ap.add_argument('--nminors', type=int, default=12)
args = ap.parse_args()
pars = args.pars.split(','); free = [v for v in args.free.split(',') if v]; L = args.stage; prime = args.prime
ts = time.time()
M = ParametricModel(L, pars, free, prime, (), rank=False, relations={})
M.span = False
C = M.ctx; names = list(M.names)
for lev in (1, 2):
    assert not any(M.residual(lev))
for lev in range(3, L + 1):
    last = (lev == L and lev >= 4)
    M.step(lev, last)
    if not last:
        M.eqs.append(dyG_series(M, lev - 3)[lev - 3]); M.eliminate(lev)
eqs = [e for e in M.eqs if e]
par_idx = [names.index(n) for n in M.free_parameters]
eqs, pivots = pseudo_eliminate(eqs, None, C, names, par_idx, set(), verbose=False)
active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
kv = [j for j in active if j not in par_idx]
print('core equations', len(eqs), 'kernel variables', [names[j] for j in kv], 'pivot factors',
      sorted({str(g) for _, P in pivots for g, _ in P.factor()[1]}), round(time.time() - ts, 1), 's')
# split every equation into monomials in the kernel variables with coefficients in F_p[parameters]
PC = nmod_mpoly_ctx.get(M.free_parameters, prime, 'degrevlex')
rows = []; mons = {}
for e in eqs:
    row = {}
    for m, c in e.to_dict().items():
        km = tuple(m[j] for j in kv); pm = tuple(m[j] for j in par_idx)
        row.setdefault(km, {})[pm] = int(c)
    rows.append({km: PC.from_dict(d) for km, d in row.items()})
    for km in row:
        mons[km] = mons.get(km, 0) + 1
cols = sorted(mons, key=lambda t: (sum(t), t))
print('monomials in the kernel variables:', len(cols), 'max degree', max(sum(t) for t in cols), 'rows', len(rows))
if len(rows) < len(cols):
    print('fewer equations than monomials: the linearisation gives no condition'); sys.exit()
# generic rank at a random parameter point
rng = random.Random(3)
pt = [rng.randrange(1, prime) for _ in par_idx]
A0 = nmod_mat([[int(r.get(c, PC.constant(0))(*pt)) if c in r else 0 for c in cols] for r in rows], prime)
rk = A0.rank()
print('rank of the linearised system at a random parameter point:', rk, 'of', len(cols), 'columns')
if rk < len(cols):
    print('rank deficient at a random point: no conclusion from the linearisation'); sys.exit()


def det_poly(sel):
    """determinant of the square matrix (rows sel, all cols) over F_p[parameters], by fraction-free elimination"""
    n = len(cols)
    Mx = [[rows[i].get(c, PC.constant(0)) for c in cols] for i in sel]
    prev = PC.constant(1); sign = 1
    for k in range(n - 1):
        piv = next((i for i in range(k, n) if Mx[i][k]), None)
        if piv is None:
            return PC.constant(0)
        if piv != k:
            Mx[k], Mx[piv] = Mx[piv], Mx[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = Mx[i][j] * Mx[k][k] - Mx[i][k] * Mx[k][j]
                q, r = divmod(num, prev)
                assert not r
                Mx[i][j] = q
        prev = Mx[k][k]
    return sign * Mx[n - 1][n - 1]


g = None
for trial in range(args.nminors):
    # choose rows giving a nonsingular minor at the random point
    for _ in range(200):
        sel = sorted(rng.sample(range(len(rows)), len(cols)))
        if nmod_mat([[int(rows[i][c](*pt)) if c in rows[i] else 0 for c in cols] for i in sel], prime).rank() == len(cols):
            break
    else:
        continue
    d = det_poly(sel)
    g = d if g is None else g.gcd(d)
    fac = g.factor()
    print('minor', trial, 'rows', sel, 'degree', d.total_degree(), '-> gcd so far:',
          [(str(f), k) for f, k in fac[1]], flush=True)
    if g.is_constant():
        break
print('RESULT gcd of', args.nminors, 'maximal minors:', [(str(f), k) for f, k in g.factor()[1]])
low = M.physical_low_map
print('physical parameters:', low)
