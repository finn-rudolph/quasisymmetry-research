"""M141: do stellarator-symmetric non-Killing helical-axis germs with pressure pass level 5?  Exact system from
engine_hel.py (EngineP on kappa = k0, T = T0 constant, P = x, x' = x^2 + C), all constants symbolic.

Equations: the x-coefficients of the level conditions Q2 (level 3), C3, Q3 (level 4), C42, C43, Q4 (level 5).
Unknowns: L, k0, nui, nu, T0, b20, b02, c30, c12, j2, I2, pp, I4 (levels <= 4) and e40, e22, e04, j4, pp2 (level 5).
Relations L k0 = 1, nui nu = 1; guards T0 != 0 and C != 0 (non-Killing).
Runs (msolve, qslib.msolve, two primes; guard weight 4; -l 44 where [1] is expected, -l 2 otherwise):
  lev4: levels <= 4 only, guard C -> must NOT be [1] (the 3-dim family);
  lev5: levels <= 5, guard C -> [1] means: no non-Killing symmetric helical-axis germ passes level 5;
  kill5: levels <= 5 with C = 0 instead of the guard -> must NOT be [1] (Killing helices pass level 5).
Also checks the level-<=4 equations at the helical_points.py points mod 10007 (other derivation, exact mod q).
Usage: helical_level5.py [points.json] [--no-msolve]
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))
from engine_hel import EngineHel  # noqa: E402
from qslib import msolve  # noqa: E402
from flint import fmpq  # noqa: E402

t0 = time.time()
FREE_E = '--free-e31-e13' in sys.argv     # keep the odd level-5 constants e31, e13 free (a weaker filter)
E = EngineHel(zero=('b11', 'c21', 'c03') if FREE_E else ('b11', 'c21', 'c03', 'e31', 'e13'))
E.setB()
E.first_order()
assert E.terminal(2).is_zero()
conds = {}
c2, Q2 = E.level(2)
conds['Q2'] = Q2
c3, Q3 = E.level(3)
conds['C3'], conds['Q3'] = c3[2], Q3
c4, Q4 = E.level(4)
conds['C42'], conds['C43'], conds['Q4'] = c4[2], c4[3], Q4
ix = E.idx['x']
iu, iv = E.idx['u'], E.idx['v']


def xcoeffs(p):
    out = {}
    for m, c in p.to_dict().items():
        assert m[iu] == 0 and m[iv] == 0
        mm = list(m)
        e = mm[ix]
        mm[ix] = 0
        out.setdefault(e, {})[tuple(mm)] = c
    return [E.ctx.from_dict(d) for e, d in sorted(out.items())]


def xcoeffs_at0(p):
    d = {m: c for m, c in p.to_dict().items() if m[ix] == 0}
    return E.ctx.from_dict(d) if d else None


EQ = {k: xcoeffs(v) for k, v in conds.items()}
print('x-coefficient equations:', {k: len(v) for k, v in EQ.items()}, '%.1fs' % (time.time() - t0), flush=True)
LEV4 = EQ['Q2'] + EQ['C3'] + EQ['Q3']
LEV5 = LEV4 + EQ['C42'] + EQ['C43'] + EQ['Q4']
g = E.g
rel = [g['L'] * g['k0'] - 1, g['nui'] * g['nu'] - 1]
C = E.C

def rank_mod(M, q):
    M = [list(r) for r in M]
    r = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][c] % q), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = pow(M[r][c], -1, q)
        M[r] = [v * iv % q for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % q:
                f_ = M[i][c]
                M[i] = [(a - f_ * b_) % q for a, b_ in zip(M[i], M[r])]
        r += 1
    return r


# control at the helical_points.py points (exact mod q)
args = [a for a in sys.argv[1:] if not a.startswith('--')]
if args:
    pts = json.load(open(args[0]))['survivors']
    q = 10007
    for pt in pts:
        val = {'k0': pt['k0'], 'L': pow(pt['k0'], -1, q), 'nu': pt['nu'], 'nui': pow(pt['nu'], -1, q), 'T0': pt['T0']}
        for k in ('b20', 'b02', 'c30', 'c12', 'j2', 'I2', 'pp', 'I4'):
            val[k] = pt[k]
        bad = 0
        for e in LEV4:
            s = 0
            for m, c in e.to_dict().items():
                t = int(c.p) * pow(int(c.q), -1, q) % q
                for i, ex in enumerate(m):
                    if ex:
                        t = t * pow(val[E.names[i]], ex, q) % q
                s = (s + t) % q
            bad += s != 0
        print('helical point mod %d: level-<=4 EngineHel equations nonzero: %d of %d' % (q, bad, len(LEV4)), flush=True)
        # level 5 at this point: equations affine in z = (e40, e22, e04, j4, pp2); consistent mod q?
        zn = ['e40', 'e22', 'e04', 'j4', 'pp2'] + (['e31', 'e13'] if FREE_E else [])
        nz = len(zn)
        rows = []
        for e in EQ['C42'] + EQ['C43'] + EQ['Q4']:
            row = [0] * (nz + 1)
            for m, c in e.to_dict().items():
                t = int(c.p) * pow(int(c.q), -1, q) % q
                zi = nz
                for i, ex in enumerate(m):
                    if not ex:
                        continue
                    nm = E.names[i]
                    if nm in zn:
                        assert ex == 1 and zi == nz, 'not affine in the level-5 constants'
                        zi = zn.index(nm)
                    else:
                        t = t * pow(val[nm], ex, q) % q
                row[zi] = (row[zi] + t) % q
            rows.append(row)
        rA, rM = rank_mod([r[:nz] for r in rows], q), rank_mod(rows, q)
        print('   level 5 at this point: %d equations in %d unknowns %s, rank %d, augmented %d -> %s'
              % (len(rows), nz, zn, rA, rM, 'PASS' if rA == rM else 'FAIL'), flush=True)
        # non-member control: I2 + 1
        val2 = dict(val, I2=(val['I2'] + 1) % q)
        bad2 = sum(1 for e in LEV4 if sum(int(c.p) * pow(int(c.q), -1, q) * 
                   __import__('math').prod(pow(val2[E.names[i]], ex, q) for i, ex in enumerate(m) if ex)
                   for m, c in e.to_dict().items()) % q)
        print('   control (I2 + 1, not a member): level-<=4 equations nonzero: %d of %d' % (bad2, len(LEV4)), flush=True)

used = ['L', 'k0', 'nui', 'nu', 'T0', 'b20', 'b02', 'c30', 'c12', 'j2', 'I2', 'pp', 'I4', 'e40', 'e22', 'e04', 'j4',
        'pp2']
if '--no-msolve' in sys.argv:
    sys.exit(0)
out = {}
# The exact argument (no level-5 constant enters): the top x-coefficient of Q4 (x^6) and R0 (the helical family's
# linear residual, helical_solve.py) force nu = 0.
k0_, T0_, nu_, I2_ = g['k0'], g['T0'], g['nu'], g['I2']
top = E.red(EQ['Q4'][-1] * nu_ ** 3)
print('Q4, coefficient of x^6, times nu^3:', top)
R0 = 13 * I2_ * k0_ ** 2 - 14 * T0_ * k0_ ** 2 - 37 * nu_
comb = E.red(top * fmpq(5, 108) + 7 * R0)
print('(5/108) nu^3 [Q4]_x^6 + 7 R0 =', comb, flush=True)
# msolve: lev5 = all levels <= 5 as identities in x, guards T0, C (non-Killing): [1] expected.
# kill5 = the positive control: a Killing helix is the single point x = 0 with C = 0, so only the x^0 coefficients
#   are conditions there; must NOT be [1].  (Levels <= 4 alone on the family, positive-dimensional: killed at 3 GB.)
X0 = [xcoeffs_at0(v) for v in conds.values()]
X0 = [e for e in X0 if e is not None]
tag = '_free' if FREE_E else ''
for lab, eqs, guards, extra, la, primes, tmo in (
        ('lev5' + tag, LEV5, [g['T0'], C], [], 44, (65521, 1073741789), 1200),
        ('kill5' + tag, X0, [g['T0']], [C], 2, (65521, 1073741789), 600)):
    for prime in primes:
        path = HERE / 'runs' / ('helical_%s_p%d.ms' % (lab, prime))
        polys = [e for e in eqs + rel + extra if not e.is_zero()]
        info = msolve.write_input(str(path), polys, prime, guards=guards, guard_weight=4)
        lint = msolve.lint_file(str(path)).summary()
        run = msolve.run_msolve(str(path), timeout=tmo, threads=4, linalg=la)
        ans = run.answer
        res = 'NO ANSWER (%s)' % ans.reason if not ans.ok else ('[1] UNIT' if ans.is_unit else
                                                                 'BASIS (%d elements)' % len(ans.basis))
        print('%s mod %d: %d polys, %d variables; lint %s; %s; %s' % (lab, prime, info.n_polys, len(info.variables),
                                                                     lint, res, run.summary()), flush=True)
        out['%s_p%d' % (lab, prime)] = res
(HERE / 'runs' / ('helical_level5%s_out.json' % tag)).write_text(json.dumps(out, indent=1))
print('done %.1fs' % (time.time() - t0))
