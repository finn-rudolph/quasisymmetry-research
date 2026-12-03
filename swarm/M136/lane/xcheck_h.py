"""M136: cross-check of the H-row equations G of stratum.py (--hrows) against the numeric Hurwitz evaluation of the
rows L5_W12, L5_H22, L5_H13 along the orbit (brief/l5w.py with M132's hz.py, unknowns mFFF, mFGG, hFFF, hFFFF).
Stratum 1 (no substitution). For each G(a, b, c): numeric det5 of (W_0, W_1, H_a, H_b, H_c) in the columns
(mFFF, mFGG, hFFF, hFFFF, 1) must equal the symbolic G times a unit monomial in gam, bet: the ratio is the same at two
points with the same gam, bet and different rho and constants; and G != 0 at random points.
Usage: xcheck_h.py EQDUMP (from stratum.py PICKLE 1 ... --hrows ... --dumpeqs EQDUMP)"""
import pickle, sys, random
from pathlib import Path
from flint import nmod_mpoly_ctx
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'swarm/M136/brief')); sys.path.insert(0, str(ROOT / 'swarm/M132/lane'))
import l5w, hz
from sympy import sqrt_mod, Matrix
l5w.MS = ('mFFF', 'mFFG', 'mFGG', 'mGGG', 'hFFF', 'hFFFF')
eq = pickle.load(open(sys.argv[1], 'rb'))
names = eq['names']; p = 65537
assert not eq['subs'] and not eq['fix']
I = int(sqrt_mod(-1, p)); I = min(I, p - I)
ctx = nmod_mpoly_ctx.get(names, modulus=p)
EQ = {lb: ctx.from_dict(f) for lb, f in zip(eq['labels'], eq['eqs']) if lb.startswith('G')}
mdl = hz.Model(); raw = l5w.load_rows(('L5_W12', 'L5_H22', 'L5_H13'))
U = ('mFFF', 'mFGG', 'hFFF', 'hFFFF', None)
rng = random.Random(23)


def numrows(pt):
    gam, bet, rho, hF, hFF, omF, lFF, lGG = pt
    rs, _ = l5w.run_point(hz.fix_state(gam, bet, rho, I, p), [hF, hFF, omF, lFF, lGG], p, I, 4, raw, mdl)
    row = lambda nm, k: [rs[nm].get(u, [0] * 5)[k] for u in U]
    return row


def det5(rows):
    return int(Matrix(rows).det()) % p


ok = True
for trial in range(2):
    gb = [rng.randrange(1, p), rng.randrange(1, p)]
    ratios = {}
    for rep in range(2):
        pt = gb + [rng.randrange(p) for _ in range(6)]
        row = numrows(pt)
        for lb, g in EQ.items():
            a, b, c = lb[1:].split('_')
            hr = [row('L5_H' + x[1:3], int(x[3])) for x in (a, b, c)]
            dn = det5([row('L5_W12', 0), row('L5_W12', 1)] + hr)
            ds = int(g(*pt)) % p
            r = dn * pow(ds, -1, p) % p if ds else None
            ratios.setdefault(lb, []).append((dn, ds, r))
    for lb, v in ratios.items():
        good = all(x[1] for x in v) and v[0][2] == v[1][2]
        ok &= good
        print('gam, bet = %s  %s: numeric/symbolic ratio %s, %s -> %s' % (gb, lb, v[0][2], v[1][2], 'OK' if good else 'FAIL'))
print('ALL OK' if ok else 'SOME FAIL')
