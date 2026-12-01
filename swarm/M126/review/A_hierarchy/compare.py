"""Exact comparison of my polynomials (mine/*.txt, from hier.py) with the lane's (../lanepolys/*.txt) and with the
displayed formulas of result.md (Thm 3, Thm 4 items 1-3, Thm 6), in the ring
Q(i)[K, Kb, g, gb, 1/K, 1/Kb, Q_j, Qb_j, constants]  (Laurent normal form in K, Kb; Iu^2 = -1)."""
import os, re, sys, time
import sympy as sp
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.join(HERE, '..', 'lanepolys')
MINE = os.path.join(HERE, 'mine')
NQ = 14
consts = ['hF', 'hFF', 'hFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG']
names = ['Iu', 'K0', 'Kb0', 'g', 'gb', 'u', 'ub'] + [f'Q{j}' for j in range(NQ)] + [f'Qb{j}' for j in range(NQ)] + consts
R, *gens = ring(','.join(names), QQ)
V = dict(zip(names, gens)); ix = {n: i for i, n in enumerate(names)}; NG = len(names)
S = {n: sp.Symbol(n) for n in names}

def mk(d):
    return R({m: c for m, c in d.items() if c})

def norm(p):
    out = {}
    for m, c in p.items():
        ml = list(m)
        e = ml[0]
        if e >= 2:
            c = c * (-1 if (e // 2) % 2 else 1); ml[0] = e % 2
        for a, b in [(ix['K0'], ix['u']), (ix['Kb0'], ix['ub'])]:
            k = ml[a] - ml[b]
            ml[a], ml[b] = (k, 0) if k >= 0 else (0, -k)
        mt = tuple(ml)
        out[mt] = out.get(mt, 0) + c
    return mk(out)

def parse(text, lane):
    t = text.strip().replace('^', '**')
    if lane:
        t = re.sub(r'\bg0\b', 'g', t); t = re.sub(r'\bgb0\b', 'gb', t)
        t = re.sub(r'\bu0\b', 'u', t); t = re.sub(r'\bub0\b', 'ub', t)
        t = re.sub(r'\bI\b', 'Iu', t)
    e = sp.sympify(t, locals=S)
    assert e.free_symbols <= set(S.values()), e.free_symbols - set(S.values())
    return norm(R.from_expr(e))

def load(d, name, lane):
    with open(os.path.join(d, name + '.txt')) as f:
        return parse(f.read(), lane)

def conj(p):
    perm = list(range(NG))
    def sw(a, b):
        perm[ix[a]], perm[ix[b]] = ix[b], ix[a]
    sw('K0', 'Kb0'); sw('g', 'gb'); sw('u', 'ub')
    for j in range(NQ):
        sw(f'Q{j}', f'Qb{j}')
    return mk({tuple(m[perm[i]] for i in range(NG)): c * (-1 if m[0] % 2 else 1) for m, c in p.items()})

Iu, K, Kb, g, gb = V['Iu'], V['K0'], V['Kb0'], V['g'], V['gb']
hF, hFF, hFFF, omF, omG, lFF, lFG, lGG = [V[n] for n in consts]
Qj = [V[f'Q{j}'] for j in range(NQ)]; Qbj = [V[f'Qb{j}'] for j in range(NQ)]
Dimg = {ix['K0']: g - 2 * Kb * Qj[0], ix['Kb0']: gb - 2 * K * Qbj[0],
        ix['g']: hF * K - 2 * gb * Qj[0], ix['gb']: hF * Kb - 2 * g * Qbj[0],
        ix['u']: -V['u']**2 * (g - 2 * Kb * Qj[0]), ix['ub']: -V['ub']**2 * (gb - 2 * K * Qbj[0])}
for j in range(NQ - 1):
    Dimg[ix[f'Q{j}']] = Qj[j + 1]; Dimg[ix[f'Qb{j}']] = Qbj[j + 1]
def D(p):
    out = R.zero
    for i, img in Dimg.items():
        d = p.diff(gens[i])
        if d:
            out += d * img
    return norm(out)

def at_Q0(p):
    return mk({m: c for m, c in p.items() if all(m[ix[f'Q{j}']] == 0 and m[ix[f'Qb{j}']] == 0 for j in range(NQ))})

def subs_consts(p, vals):
    """substitute constants by ring elements"""
    e = p.as_expr().subs({S[k]: v.as_expr() if hasattr(v, 'as_expr') else v for k, v in vals.items()})
    return norm(R.from_expr(sp.expand(e)))

def report(label, ok, extra=''):
    print(f"{label:60s} {'AGREES' if ok else 'DIFFERS'} {extra}", flush=True)

results = {}
mine = {k: load(MINE, k, False) for k in ['c', 'C3', 'O', 'w11', 'e03', 'e12', 'w0', 'H2_20', 'H2_02', 'H2_11']}
lane = {k: load(LANE, k, True) for k in ['c', 'C3', 'O', 'w11', 'e03', 'e12', 'w0']}
for k in ['w0', 'c', 'C3', 'O', 'w11', 'e03', 'e12']:
    d = norm(mine[k] - lane[k])
    info = f"(mine {len(mine[k])} terms, lane {len(lane[k])} terms)"
    if d != 0:
        # look for a constant normalisation factor
        m0, c0 = next(iter(lane[k].items()))
        lam = mine[k].get(m0, 0) / c0 if c0 else None
        info += f" diff has {len(d)} terms; mine - {lam}*lane = 0: {norm(mine[k] - lam * lane[k]) == 0 if lam else None}"
        with open(os.path.join(HERE, f'diff_{k}.txt'), 'w') as f:
            f.write(str(d.as_expr()) + '\n')
    report(f'{k}: mine == lane polynomial', d == 0, info)
    results[k] = d == 0

# reality / structural checks
report('w0 == 2i(K gb - Kb g) and D(w0) == 0', mine['w0'] == norm(2 * Iu * (K * gb - Kb * g)) and D(mine['w0']) == 0)
report('C3 real', conj(mine['C3']) == mine['C3'])
report('w11: conj(w11) == -w11 (purely imaginary)?', conj(mine['w11']) == norm(-mine['w11']), '(info only)')
report('w11: conj(w11) == w11 (real)?', conj(mine['w11']) == mine['w11'], '(info only)')

# ---- displayed formula Thm 4 item 1 ----
w0 = norm(2 * Iu * (K * gb - Kb * g))
absK2, absQ2 = K * Kb, Qj[0] * Qbj[0]
dQ2 = Qj[1] * Qbj[0] + Qj[0] * Qbj[1]
ddQ2 = Qj[2] * Qbj[0] + 2 * Qj[1] * Qbj[1] + Qj[0] * Qbj[2]
Q, Qb = Qj[0], Qbj[0]
c_disp = (QQ(1, 3) * Kb * (absK2 * Q - Qj[2] - 8 * absQ2 * Q) + QQ(4, 3) * K * dQ2 + QQ(1, 3) * Qj[1] * gb
          - QQ(2, 3) * absQ2 * g - QQ(1, 6) * K**3 * Qb + QQ(17, 24) * K**2 * gb - QQ(3, 4) * absK2 * g
          + Iu * w0 / 12 * (omF * K + omG * g))
report('c == displayed Thm 4.1 formula', norm(mine['c'] - c_disp) == 0)
A1 = K * Qb * g + Kb * Q * gb; A2 = K**3 * Qb * gb + Kb**3 * Q * g; A3 = K**2 * Qb + Kb**2 * Q
C3_disp = (8 * absK2 * ddQ2 + 16 * A3 * dQ2 - absK2 * (Kb**2 * Qj[1] + K**2 * Qbj[1])
           + 4 * (K * Qb * gb * Qj[1] + Kb * Q * g * Qbj[1]) + 4 * absK2 * absQ2 * (absK2 - hF) - 8 * absQ2 * A1
           - 2 * (K**4 * Qb**2 + Kb**4 * Q**2) + QQ(17, 2) * A2 - QQ(23, 2) * absK2 * A1 + 4 * absK2 * g * gb
           + 5 * hF * absK2**2 - hFF * absK2**2 - omF * (absK2 * g * gb - 2 * absK2 * A1 + 2 * A2)
           - omG * (hF * absK2 * (Kb * g + K * gb) - 2 * absK2 * (Q * gb**2 + Qb * g**2) + 2 * g * gb * A3))
C3_disp = norm(C3_disp)
report('C3 == displayed Thm 4.2 formula', norm(mine['C3'] - C3_disp) == 0, f'(displayed: {len(C3_disp)} monomials)')
report('zeta^2 coeff of (H-h)_2 == C3/(2K^2)', norm(2 * K**2 * mine['H2_20'] - mine['C3']) == 0)
report('zeta zetab coeff of (H-h)_2 == C3/|K|^2', norm(K * Kb * mine['H2_11'] - mine['C3']) == 0)
report('zetab^2 coeff of (H-h)_2 == C3/(2Kb^2)', norm(2 * Kb**2 * mine['H2_02'] - mine['C3']) == 0)
# Thm 4 item 3: C3 at Q = 0
dK2_Q0 = g * Kb + K * gb
C3_Q0 = norm(absK2 * ((4 - omF) * g * gb - omG * hF * dK2_Q0 + (5 * hF - hFF) * absK2))
report('C3 at Q=0 == |K|^2[(4-omF)|g|^2 - omG hF(|K|^2)\' + (5hF-hFF)|K|^2]', norm(at_Q0(mine['C3']) - C3_Q0) == 0)

# ---- Theorem 6 ----
spec = {'omF': 4, 'omG': 0, 'hFF': 5 * hF}
w11s = subs_consts(at_Q0(mine['w11']), spec)
w11_t6 = norm(-w0 / 2 * ((8 + 2 * lFF) * absK2 + hF + 2 * lGG * g * gb + 2 * lFG * dK2_Q0))
report('Thm 6: w11 (Q=0, omF=4, omG=0, hFF=5hF) identity', norm(w11s - w11_t6) == 0)
if norm(w11s - w11_t6) != 0:
    print('   difference:', norm(w11s - w11_t6).as_expr())
spec2 = dict(spec); spec2.update({'lFG': 0, 'lFF': -4 - hF * lGG})
e12s = subs_consts(at_Q0(mine['e12']), spec2)
rhs = norm((44 * hF - 4 * hFFF) * absK2**2 - (K * gb - Kb * g)**2)
report('Thm 6: 8 Kb e12 == (44hF - 4hFFF)|K|^4 - (K gb - Kb g)^2', norm(8 * Kb * e12s - rhs) == 0)
if norm(8 * Kb * e12s - rhs) != 0:
    print('   8 Kb e12 =', norm(8 * Kb * e12s).as_expr())
report('  ... second form: == (44hF-4hFFF)|K|^4 + w0^2/4', norm(rhs - norm((44 * hF - 4 * hFFF) * absK2**2 + w0**2 / 4)) == 0)
# also with the lane's own polynomials (same identities)
w11l = subs_consts(at_Q0(lane['w11']), spec)
e12l = subs_consts(at_Q0(lane['e12']), spec2)
report('Thm 6 identities with the LANE polynomials', norm(w11l - w11_t6) == 0 and norm(8 * Kb * e12l - rhs) == 0)
print(f'done in {time.time()-T0:.1f}s')
