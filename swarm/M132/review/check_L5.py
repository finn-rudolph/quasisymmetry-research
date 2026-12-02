"""Referee of M132: does the candidate P* extend to LEVEL 5 (third order in the distance -> fourth order: H - h to
order 4, W - w to order 3)?  Uses the referee's own level-5 helical system (hel_sys_L5.json from
nearaxis_helical_gen.py with LEVEL=5).  At P* (both conjugates sqrt(D) -> +-sqrt(D), both signs (w, y) -> +-(w, y)),
with the level-4 constants of exact_point.json, omG = lFG = 0 and hFFF solved from level 4, the level-5 conditions
are LINEAR in the five new constants (hFFFF, mFFF, mFFG, mFGG, mGGG).  EXACT Gaussian elimination over
K1 = Q(sqrt D)(gam): rank of the coefficient matrix and of the augmented matrix.
Usage: python check_L5.py hel_sys_L5.json"""
import json, sys
from fractions import Fraction as Fr
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ARGV = list(sys.argv)
sys.argv = sys.argv[:1] + [str(HERE / 'hel_sys.json')]   # level-4 system for the imported check
import check_candidate_indep as C0   # K0, K1 arithmetic, val, todict, ev (runs its level-4 check on import: harmless)

S = json.loads(Path(ARGV[1]).read_text())
VARS = S['vars']
syms = sp.symbols(VARS)
NEW = ['hFFFF', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
inew = [VARS.index(v) for v in NEW]


def todict(s):
    P = sp.Poly(sp.sympify(s.replace('^', '**'), locals=dict(zip(VARS, syms))), *syms)
    return list(zip(P.monoms(), [Fr(int(c.p), int(c.q)) for c in P.coeffs()]))


eqs = []
for nm, rows in S['conds'].items():
    for k, re, im in rows:
        for part, s_ in (('re', re), ('im', im)):
            t = todict(s_)
            if t:
                eqs.append(('%s x^%d %s' % (nm, k, part), nm, t))
lvl4 = {'H_02', 'H_11', 'H_20', 'H_03', 'H_12', 'H_21', 'H_30', 'W_11'}
for name, nm, t in eqs:
    for m, c in t:
        assert sum(m[i] for i in inew) <= 1, 'not linear in the new constants: ' + name
K0, K1 = C0.K0, C0.K1


def k1inv(z):
    a, b = z.a, z.b
    n = a * a - b * b * K1.G
    ni = n.inv()
    return K1(a * ni, K0(0) - b * ni)


def rank(M):
    M = [list(r) for r in M]
    rk, col, ncol = 0, 0, len(M[0]) if M else 0
    rows = len(M)
    for col in range(ncol):
        piv = next((r for r in range(rk, rows) if not M[r][col].iszero()), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = k1inv(M[rk][col])
        M[rk] = [v * inv for v in M[rk]]
        for r in range(rows):
            if r != rk and not M[r][col].iszero():
                f = M[r][col]
                M[r] = [a - f * b for a, b in zip(M[r], M[rk])]
        rk += 1
    return rk


ih = VARS.index('hFFF')
for emb in (1, -1):
    for sgn in (1, -1):
        G = C0.val('gam*gam', emb)
        K1.G = G
        gam = K1(K0(0), K0(sgn))
        GB = C0.val('gam*bet', emb)
        w = gam * (K0(1) - GB * G.inv() * K0(2))
        vals = {'w': w, 'y': gam, 'omG': K1(0), 'lFG': K1(0)}
        for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG'):
            vals[k] = K1(C0.val(k, emb))
        # hFFF from the level-4 equations
        hs = None
        for name, nm, t in eqs:
            if nm not in lvl4 or not any(m[ih] == 1 for m, c in t):
                continue
            base = [vals.get(v, K1(0)) for v in VARS]
            r0 = C0.ev(t, base)
            b1 = list(base)
            b1[ih] = K1(1)
            r1 = C0.ev(t, b1) - r0
            if not r1.iszero():
                hs = K1(0) - r0 * k1inv(r1)
                break
        vals['hFFF'] = hs
        base = [vals.get(v, K1(0)) for v in VARS]
        bad4 = [name for name, nm, t in eqs if nm in lvl4 and not C0.ev(t, base).iszero()]
        rows = []
        for name, nm, t in eqs:
            if nm in lvl4:
                continue
            r0 = C0.ev(t, base)
            row = []
            for i in inew:
                b1 = list(base)
                b1[i] = K1(1)
                row.append(C0.ev(t, b1) - r0)
            rows.append(row + [K1(0) - r0])
        rA = rank([r[:-1] for r in rows])
        rAb = rank(rows)
        print('emb %+d sign %+d: hFFF = %.12g; level-4 equations nonzero: %d; level-5 equations: %d in %d new constants;'
              ' rank A = %d, rank [A|b] = %d -> %s' % (emb, sgn, float(hs.a), len(bad4), len(rows), len(NEW), rA, rAb,
              'CONSISTENT (extends to level 5)' if rA == rAb else 'INCONSISTENT: P* does NOT extend to level 5'),
              flush=True)
