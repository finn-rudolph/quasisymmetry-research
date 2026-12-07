"""Referee's re-derivation of subwall.md (M154) from the statement's rows, in the referee's own engine.

Setting: D-regular nu over t = 0, x in O with transcendental residue X, nu(z) < 0 < nu(t z^2) (0 < w < 1).
Every cleared equation rho = sum_a T^(a+o) rho_a, rho_a in Q[Z, x, l_j, p_j, b, h, profiles] (polynomial in Z).
Lemma 1 (precision) needs: (even rows) layer 1 has only odd Z-degrees; (odd rows) layer 0 is Z * g.
Then: odd rows at B = 0 (Z^1 coefficient of layer 0) vanish at the residue; even rows: Z^0 part vanishes at the
residue and, to first order, rho_0 = f0 + Z^2 f1 mod (valuation > nu(B)).
"""
import sys
import time
import sympy as sp

sys.path.insert(0, 'swarm/M154/review')
from faces_own import faces, SYM

t0 = time.time()
Z, x, b, h = SYM['Z'], SYM['x'], SYM['b'], SYM['h']
l = [SYM[f'l{j}'] for j in range(9)]
p = [SYM[f'p{j}'] for j in range(9)]
X, L, P = sp.symbols('X L P')
prof = [SYM[n] for n in ('hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG')]

F = faces(None, prec=6)
print(f'faces computed, {time.time()-t0:.1f}s', flush=True)


def zpart(f, k):
    return sp.expand(sp.Poly(sp.expand(f), Z).coeff_monomial(Z ** k))


def jets(f):
    return sorted(str(s) for s in sp.expand(f).free_symbols if str(s)[0] in 'lp' and str(s)[1:].isdigit())


print('== parity and jets of the layers (Lemma 1 inputs)')
for nm, (o, lay) in F.items():
    par = []
    for i, f in enumerate(lay[:4]):
        if f == 0:
            par.append('0')
            continue
        degs = sorted({m[0] for m in sp.Poly(sp.expand(f), Z).monoms()})
        par.append(f'{min(degs)}..{max(degs)}' + ('e' if all(d % 2 == 0 for d in degs) else 'o' if all(d % 2 for d in degs) else 'MIXED'))
    print(f'{nm}: lowest T^{o}; Z-degrees of layers 0..3: {par}; jets of layer 0: {jets(lay[0])}; b in layer 0: {lay[0].has(b)}')

# residue substitution for the leading faces: x -> X, l0 -> L, l1 -> dL etc.
dL, d2L, dP, d2P = sp.symbols('dL d2L dP d2P')
res = {x: X, l[0]: L, l[1]: dL, l[2]: d2L, p[0]: P, p[1]: dP, p[2]: d2P}

print('== Step 1: odd rows at B = 0')
g = {}
for nm in ('E2', 'R1', 'R2'):
    g[nm] = sp.expand(zpart(F[nm][1][0], 1).xreplace(res))
    print(nm, 'Z^1 coefficient of layer 0 at the residue:', sp.factor(g[nm]))
# combination of E2 and R1 free of dL, dP, d2L, d2P
a1, a2 = sp.symbols('a1 a2')
comb = sp.expand(a1 * g['E2'] + a2 * g['R1'])
eqs = []
for s in (dL, dP, d2L, d2P):
    if comb.has(s):
        eqs += sp.Poly(comb, s).coeffs()[:-1] if False else [sp.expand(comb).coeff(s)]
sol = sp.solve(eqs, [a1], dict=True)
print('derivative-free combination condition:', sol)
if sol:
    cc = sp.factor(sp.expand(comb.subs(sol[0]).subs(a2, 1)))
    print('  combination =', cc)
print('== the even combination W = R1 - T^2 R2 (lowest layer)')
oW, layW = F['W']
print('W: lowest T^', oW, '; Z-degrees of layer 0:', sorted({m[0] for m in sp.Poly(sp.expand(layW[0]), Z).monoms()}),
      '; layer 1:', sorted({m[0] for m in sp.Poly(sp.expand(layW[1]), Z).monoms()}))
w0 = zpart(layW[0], 0)
print('  jets in spin-free part of W:', jets(w0))
# at L = 4X/3: l0 = 4x/3 exactly in residue, dL = 4/3 (h - X^2), d2L = 4/3 * (-2X)(h - X^2)
dX = h - X ** 2
Lsub = {x: X, l[0]: sp.Rational(4, 3) * X, l[1]: sp.Rational(4, 3) * dX, l[2]: sp.Rational(4, 3) * sp.diff(dX, X) * dX,
        l[3]: sp.Rational(4, 3) * sp.diff(sp.diff(dX, X) * dX, X) * dX}
print('  spin-free W at L = 4X/3:', sp.factor(sp.expand(w0.xreplace(Lsub))))
print('  (profile-dependent? ', any(sp.expand(w0.xreplace(Lsub)).has(q) for q in prof), ')')
print('== trace at L = 2X')
L2 = {L: 2 * X, dL: 2 * dX}
for nm in ('E2', 'R1'):
    print(f'  {nm} at B=0, L=2X:', sp.factor(sp.expand(g[nm].subs(L2))))

print('== Step 2: spin-free parts of the even rows at l = 2x (as polynomials in x)')
dx = h - x ** 2
base = {l[0]: 2 * x, l[1]: 2 * dx, l[2]: 2 * sp.diff(dx, x) * dx}
base[l[3]] = sp.expand(sp.diff(base[l[2]], x) * dx)
base[l[4]] = sp.expand(sp.diff(base[l[3]], x) * dx)
conds = []
for nm in ('E1', 'R0', 'R3', 'R4', 'R5', 'R6', 'R7', 'W'):
    f0 = zpart(F[nm][1][0], 0)
    e = sp.expand(f0.xreplace(base))
    cs = sp.Poly(e, x).coeffs() if e != 0 else []
    print(f'  {nm}: jets {jets(f0)}; x-coefficients: {len(cs)}')
    conds += cs
for hv, name in ((0, 'h_F = 0'), (None, 'h_F symbolic')):
    cc = [sp.expand(c.subs(h, hv)) if hv is not None else c for c in conds]
    cc = [c for c in cc if c != 0]
    Gb = sp.groebner(cc, *prof, h, order='lex') if hv is None else sp.groebner(cc, *prof, order='lex')
    print(f'  stratum ideal ({name}):', list(Gb.exprs))

print('== Step 3: first order in (n0, n1, B) for the even rows')
n0, n1, Bv = sp.symbols('n0 n1 B')
forms = {}
for nm in ('E1', 'R0', 'R3', 'R4', 'R5', 'R6', 'R7'):
    lay0 = sp.expand(F[nm][1][0])
    f0, f1 = zpart(lay0, 0), zpart(lay0, 2)
    # l0 = 2x + n0, l1 = 2(h - x^2) + n1 (the 2 b t z term is of valuation > nu(B)); p1 = p0 (x - p0) + m
    sub0 = {l[0]: 2 * x + n0, l[1]: 2 * dx + n1}
    e0 = sp.expand(f0.xreplace(sub0))
    lin0 = sp.expand(sum(sp.diff(e0, v).subs({n0: 0, n1: 0}) * v for v in (n0, n1)))
    zero0 = sp.expand(e0.subs({n0: 0, n1: 0}))
    e1 = sp.expand(f1.xreplace({l[0]: 2 * x, l[1]: 2 * dx, p[1]: p[0] * (x - p[0])}))
    forms[nm] = (zero0, lin0, e1)
    print(f'  {nm}: jets of f1: {jets(f1)}; zeroth order (must vanish on the stratum): {len(sp.Poly(zero0, x).coeffs()) if zero0 != 0 else 0} x-coefficients')
# restrict to the stratum: solve the stratum ideal at h symbolic, h_F = 0 and h_F != 0 separately
print(f'done {time.time()-t0:.1f}s')
import pickle
pickle.dump({'forms': {k: tuple(str(e) for e in v) for k, v in forms.items()}, 'conds': [str(c) for c in conds]},
            open('scratch/M154review/subwall_forms.pkl', 'wb'))
