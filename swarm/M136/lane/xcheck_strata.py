"""M136: cross-check of the stratified equations (stratum.py) against the numeric Hurwitz evaluation of the W rows
along the orbit (brief/l5w.py with M132's hz.py; a different code path from the symbolic prolongation).
For stratum j: random points of S_j (gam, bet and the free constants random; hF, rho, hFF, lGG solved from KC1..KC_(j-1)
in turn, using the KC polynomials of the top dump). At each point:
 (a) numeric rows 1..j-1 have coefficient parts proportional to row 0, row j not;
 (b) every stratum equation (E_r, D_n, N_2k) evaluated symbolically = (numeric value) * (a monomial unit in gam,
     bet): checked by the ratio being the same at two points with the same gam, bet.
Usage: xcheck_strata.py TOPDUMP J EQDUMP"""
import pickle, sys, random
from pathlib import Path
from flint import nmod_mpoly_ctx
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'swarm/M136/brief')); sys.path.insert(0, str(ROOT / 'swarm/M132/lane'))
import l5w, hz
from sympy import sqrt_mod
dd = pickle.load(open(sys.argv[1], 'rb')); J = int(sys.argv[2]); eq = pickle.load(open(sys.argv[3], 'rb'))
names = dd['names']; p = dd['p']
I = int(sqrt_mod(-1, p)); I = min(I, p - I)
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
KC = [ctx.from_dict(f) for f in dd['KC']]
EQ = [ctx.from_dict(f) for f in eq['eqs']]
assert not eq['lam'] and not eq['fix']
NM = max(int(l[1:]) for l in eq['labels'] if l[0] in 'D') if any(l[0] == 'D' for l in eq['labels']) else 7
mdl = hz.Model(); raw = l5w.load_rows(('L5_W12',))
rng = random.Random(11 + J)


def point(gb):
    val = {'gam': gb[0], 'bet': gb[1], 'omF': rng.randrange(p), 'lFF': rng.randrange(p), 'hF': rng.randrange(p),
           'rho': rng.randrange(p), 'hFF': rng.randrange(p), 'lGG': rng.randrange(p)}
    for kc, v in list(zip(KC, ('hF', 'rho', 'hFF', 'lGG')))[:J - 1]:
        # kc is affine in v once the earlier ones are fixed
        a0 = int(kc(*[0 if n == v else val[n] for n in names]))
        a1 = (int(kc(*[1 if n == v else val[n] for n in names])) - a0) % p
        a2 = (int(kc(*[2 if n == v else val[n] for n in names])) - a0) % p
        assert a2 == 2 * a1 % p and a1
        val[v] = (-a0 * pow(a1, -1, p)) % p
    pt = [val[n] for n in names]
    for i in range(J - 1):
        assert int(KC[i](*pt)) == 0
    return pt


def numeric(pt):
    st = hz.fix_state(pt[0], pt[1], pt[2], I, p)
    c = [pt[ix[n]] for n in ('hF', 'hFF', 'omF', 'lFF', 'lGG')]
    rs, _ = l5w.run_point(st, c, p, I, NM, raw, mdl)
    R = rs['L5_W12']
    return [[R.get(m, [0] * (NM + 1))[n] % p for m in ('mFFF', 'mFGG', None)] for n in range(NM + 1)]


gb = (rng.randrange(1, p), rng.randrange(1, p))
ratios = []
for trial in range(2):
    pt = point(gb)
    rows = numeric(pt)
    r0 = rows[0]
    minors = [(r0[0] * rows[r][1] - r0[1] * rows[r][0]) % p for r in range(1, NM + 1)]
    ok_a = all(m == 0 for m in minors[:J - 1]) and minors[J - 1] != 0
    print('stratum %d point %d: (a) rows 1..%d proportional to row 0, row %d not: %s' % (J, trial, J - 1, J, ok_a))
    vals = {}
    for r in range(1, J):
        lam = rows[r][0] * pow(r0[0], -1, p) % p
        vals['E%d' % r] = (rows[r][2] - lam * r0[2]) % p
    for n in range(J + 1, NM + 1):
        A = [r0, rows[J], rows[n]]
        vals['D%d' % n] = (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
                           + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])) % p
    rat = {}
    for lb, f in zip(eq['labels'], EQ):
        if lb in vals:
            sv = int(f(*pt)) % p
            rat[lb] = sv * pow(vals[lb], -1, p) % p if vals[lb] else None
    ratios.append(rat)
same = all(ratios[0][k] == ratios[1][k] and ratios[0][k] is not None for k in ratios[0])
print('stratum %d: (b) symbolic/numeric ratio of %s equal at two points with the same gam, bet: %s' % (J, sorted(ratios[0]), same))
