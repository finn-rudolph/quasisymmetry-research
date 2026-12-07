"""Referee: subwall.md Step 1 (W11-type face from E1, E2 at first order in B) and Step 3 (linear forms), own engine.
Run after subwall_own.py (reads scratch/M154review/subwall_forms.pkl)."""
import sys, pickle, time
import sympy as sp
sys.path.insert(0, 'swarm/M154/review')
from faces_own import faces, SYM
t0 = time.time()
Z, x, b, h = SYM['Z'], SYM['x'], SYM['b'], SYM['h']
l = [SYM[f'l{j}'] for j in range(9)]; p = [SYM[f'p{j}'] for j in range(9)]
X, L, P, dL, dP, d2L = sp.symbols('X L P dL dP d2L')
res = {x: X, l[0]: L, l[1]: dL, l[2]: d2L, p[0]: P, p[1]: dP}
F = faces(None, prec=6, names=('E1', 'E2', 'R1', 'R2'))
def zc(f, k): return sp.expand(sp.Poly(sp.expand(f), Z).coeff_monomial(Z**k))
E1o, E1 = F['E1']; E2o, E2 = F['E2']
print('E1 lowest T^%d, E2 lowest T^%d' % (E1o, E2o))
print('Z-degrees: E1 layer1', sorted({m[0] for m in sp.Poly(E1[1], Z).monoms()}), ' E2 layer1', sorted({m[0] for m in sp.Poly(E2[1], Z).monoms()}))
f0, f1 = zc(E1[0], 0), zc(E1[0], 2)
g0, g1 = zc(E2[0], 1), zc(E2[0], 3)
r = sp.cancel(g0 / f0)
print('g0(E2) / f0(E1) =', r)
assert r.is_number
# rho = Z T^(E2o - E1o) E1 - E2/r  (B^0 parts cancel); its Z^3 coefficient of layer 0 is f1 - g1/r
W11 = sp.expand(f1 - g1 / r)
print('W11-type face (Z^3 coefficient), at the residue:', sp.factor(W11.xreplace(res)))
# check: Z-degrees of layer 1 of the combination: Z*E1_1 and E2_1 (both >= 2), so rho/Z^3 has weight >= w at layer 1
g30 = zc(F['R1'][1][0], 1).xreplace(res)
w11 = W11.xreplace(res)
f0r = f0.xreplace(res)   # C3 spin-free face (E1), vanishes at the residue
a, c = sp.symbols('a c')
comb = sp.expand(g30 + a * w11 + c * f0r)
s = sp.solve([comb.coeff(dL), comb.coeff(dP)], [a, c], dict=True)
print('derivative-free combination of W30 (R1 face), the W11-type face and the C3 face:', s)
for so in s:
    print('  =', sp.factor(comb.subs(so)))
h_ = SYM['h']
tr = sp.factor(sp.expand((w11 + 4 * f0r).subs({L: 2 * X, dL: 2 * (h_ - X**2)})))
print('trace at L = 2X (W11-type + 4 C3 face):', tr)
# Step 3: forms
D = pickle.load(open('scratch/M154review/subwall_forms.pkl', 'rb'))
n0, n1, Bv = sp.symbols('n0 n1 B')
prof = {n: SYM[n] for n in ('hFF','hFFF','hFFFF','omF','omG','lFF','lFG','lGG','mFFF','mFFG','mFGG','mGGG')}
loc = dict(SYM); loc.update({'n0': n0, 'n1': n1})
for case, strat in (('h_F = 0', {h: 0, prof['hFF']: 0, prof['hFFF']: 0, prof['hFFFF']: 0, prof['omF']: 4, prof['mFFG']: 6*prof['omG'],
                                   prof['lFF']: -4, prof['lFG']: -2*prof['omG'], prof['mFGG']: -4*prof['lGG'], prof['mFFF']: 8}),
                    ('h_F != 0', {prof['hFF']: 5*h, prof['hFFF']: 11*h, prof['hFFFF']: 6*h, prof['omF']: 4, prof['mFFG']: 0, prof['mGGG']: 0,
                                  prof['omG']: 0, prof['lFG']: 0, prof['mFGG']: -4*prof['lGG'], prof['lFF']: -4 - h*prof['lGG'], prof['mFFF']: 8 + 3*h*prof['lGG']})):
    print('==', case)
    rows = {}
    for nm, (z0, lin0, e1) in D['forms'].items():
        z0 = sp.expand(sp.sympify(z0, locals=loc).xreplace(strat)); lin0 = sp.expand(sp.sympify(lin0, locals=loc).xreplace(strat))
        e1 = sp.expand(sp.sympify(e1, locals=loc).xreplace(strat))
        assert z0 == 0, (nm, z0)
        row = [sp.factor(lin0.coeff(n0)), sp.factor(lin0.coeff(n1)), sp.factor(e1)]
        rows[nm] = row
        print(f'  {nm}: n0: {row[0]}, n1: {row[1]}, B: {row[2]}')
    M = sp.Matrix([rows[k] for k in rows])
    print('  rank of the 7 x 3 form matrix (generic):', M.rank())
    # combination killing n0, n1: left kernel of the first two columns restricted to E1, R0, R7 and to E1, R0, R3
    for trip in (('E1', 'R0', 'R7'), ('E1', 'R0', 'R3'), ('E1', 'R0', 'R5')):
        Mt = sp.Matrix([rows[k] for k in trip])
        print(f'  det({trip}) =', sp.factor(Mt.det()))
        y = sp.symbols('y0:3')
        sol = sp.solve([sum(y[i]*Mt[i, 0] for i in range(3)), sum(y[i]*Mt[i, 1] for i in range(3))], [y[0], y[1]], dict=True)[0]
        lam = sp.factor(sum((y[i]*Mt[i, 2]).subs(sol) for i in range(3)).subs(y[2], 1))
        print(f'    combination {trip[2]} + {sp.simplify(sol[y[0]].subs(y[2],1))}*{trip[0]} + {sp.simplify(sol[y[1]].subs(y[2],1))}*{trip[1]}: B-coefficient {lam}')
print(f'done {time.time()-t0:.1f}s')
