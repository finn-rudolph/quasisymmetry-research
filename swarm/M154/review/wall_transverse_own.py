"""Referee: first transverse order at the B = 4 survivors (w = 1, h_F = 0), from the statement's rows (own engine).

At the survivor: l = lam x + n, Z = A + v (A = +-2, B = A^2 = 4), P = Dz/z = v1/(A + v) + l/2, D x = -x^2 + b T Z.
mu = min(nu(T), nu(n), nu(v)) > 0; modulo valuation >= 2 mu every row is a linear form in T, n_i, v_i whose
coefficients are polynomials in the actual x (layer 0 linearized, plus T * layer 1 at the base point).
Rows: E1, E2, R0..R7, R1 - T^2 R2, R3 - T^8 R7, R4 - T^4 R6 (normalized) and their D-derivatives (exact series).
Usage: wall_transverse_own.py LAM A      (LAM = 4/3 or 4)
"""
import sys, time, pickle
import sympy as sp
sys.path.insert(0, 'swarm/M154/review')
import reng
from faces_own import to_sp, SYM
t0 = time.time()
lam = sp.Rational(sys.argv[1]); A = sp.Integer(sys.argv[2])
x, b = SYM['x'], SYM['b']
og, lgg, mggg = SYM['omG'], SYM['lGG'], SYM['mGGG']
if lam == sp.Rational(4, 3):
    strat = {'hFF': 0, 'hFFF': 0, 'hFFFF': 0, 'omF': 0, 'lFF': 0, 'lFG': 0, 'mFFF': 0, 'mFFG': 0, 'mFGG': 0}
else:
    strat = {'hFF': 0, 'hFFF': 0, 'hFFFF': 0, 'omF': -8, 'mFFG': 22*og, 'lFF': -12, 'lFG': 4*og, 'mFGG': 8*lgg, 'mFFF': -36}
strat = {SYM[k]: v for k, v in strat.items()}
strat[SYM['h']] = 0
NJ = 6
small = ['T'] + [f'n{i}' for i in range(NJ + 2)] + [f'v{i}' for i in range(NJ + 3)]
def Dfo(e):
    """first-order derivation: e = dict small-name or '0' -> sympy coefficient in x, b."""
    out = {}
    def add(k, v):
        out[k] = sp.expand(out.get(k, 0) + v)
    for k, c in e.items():
        cp = sp.diff(c, x)
        add(k, -x**2 * cp)
        if k == '0':
            add('T', b * A * cp)
        elif k == 'T':
            add('T', -lam * x / 2 * c)
        else:
            add(k[0] + str(int(k[1:]) + 1), c)
    return {k: v for k, v in out.items() if v != 0}
ell = [{'0': lam * x, 'n0': 1}]
Pp = [{'0': lam * x / 2, 'n0': sp.Rational(1, 2), 'v1': 1 / A}]
for j in range(NJ):
    ell.append(Dfo(ell[-1])); Pp.append(Dfo(Pp[-1]))
base = {SYM['Z']: A}
delta = {SYM['Z']: {'v0': 1}}
for j in range(NJ + 1):
    base[SYM[f'l{j}']] = ell[j]['0']; base[SYM[f'p{j}']] = Pp[j]['0']
    delta[SYM[f'l{j}']] = {k: v for k, v in ell[j].items() if k != '0'}
    delta[SYM[f'p{j}']] = {k: v for k, v in Pp[j].items() if k != '0'}
fullbase = dict(base); fullbase.update(strat)

eqs, _ = reng.load_equations()
eng = reng.Engine(7, h=0)
ser = {nm: eng.convert(eqs[nm])[2].normalize() for nm in ('E1', 'E2', 'R0', 'R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7')}
one = reng.ONE
ser['W'] = (ser['R1'] - ser['R2'].shiftT(2)).normalize()
ser['R37'] = (ser['R3'] - ser['R7'].shiftT(8)).normalize()
ser['R46'] = (ser['R4'] - ser['R6'].shiftT(4)).normalize()
rows = {}
for nm in list(ser):
    s = ser[nm]
    rows[nm] = s
    rows['D' + nm] = reng.D(s).normalize()
print(f'series ready {time.time()-t0:.1f}s', flush=True)
forms = {}
for nm, s in rows.items():
    assert s.n >= 2, nm
    r0, r1 = to_sp(s.c[0]), to_sp(s.c[1])
    b0 = sp.expand(r0.xreplace(fullbase))
    if b0 != 0:
        print(f'  {nm}: base value nonzero -> {sp.factor(b0)}')
        raise SystemExit(3)
    lin = {}
    for var, dv in delta.items():
        if not r0.has(var):
            continue
        cf = sp.expand(sp.diff(r0, var).xreplace(fullbase))
        if cf == 0:
            continue
        for k, c in dv.items():
            lin[k] = sp.expand(lin.get(k, 0) + cf * c)
    lin['T'] = sp.expand(lin.get('T', 0) + r1.xreplace(fullbase))
    forms[nm] = {k: v for k, v in lin.items() if v != 0}
cols = [c for c in small if any(c in f for f in forms.values())]
print('columns:', cols, f'{time.time()-t0:.1f}s', flush=True)
names = list(forms)
M = sp.Matrix([[forms[nm].get(c, 0) for c in cols] for nm in names])
nonT = [i for i, c in enumerate(cols) if c != 'T']
M0 = M[:, nonT]
profs = [og, lgg, mggg]
print('non-T columns free of profiles and b:', not any(e.has(q) for e in M0 for q in profs + [b]))
r0 = M0.rank(simplify=True)
print('rank of the non-T columns over Q(x):', r0, 'of', len(nonT))
K = M0.T.nullspace(simplify=True)
print('left-kernel dimension:', len(K), flush=True)
Tc = M[:, cols.index('T')]
conds = []
for k in K:
    e = sp.factor(sp.together((k.T * Tc)[0]))
    nume = sp.expand(sp.fraction(e)[0])
    if nume != 0:
        conds += sp.Poly(nume, x).coeffs()
print('number of conditions (x-coefficients) for the T column to lie in the span:', len(conds), flush=True)
yb = sp.Symbol('yb')
Gb = sp.groebner([sp.expand(c) for c in conds] + [b * yb - 1], og, lgg, mggg, b, yb, order='grevlex')
print('ideal of rank < full over Q(x), with b != 0 (profiles omG, lGG, mGGG and b):', list(Gb.exprs))
print(f'LAM = {lam}, A = {A}: full column rank {len(cols)} for every profile and every b != 0:', list(Gb.exprs) == [1])
print(f'done {time.time()-t0:.1f}s')
