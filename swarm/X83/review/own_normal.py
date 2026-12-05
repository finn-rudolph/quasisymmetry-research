"""X83 referee: own first transverse layer at the B = 4 survivor, from the v5 engine's layers (own_layers_v5.txt:
first nonzero T-layer and the next one of all 13 rows; x-jets already eliminated by the exact slope).
Model: T = eps*tau, l = 4x/3 + eps*nu0, D^k l = (4/3) D^k x + eps*nu_k, Z = A + eps*w0, D^k Z = eps*w_k (k >= 1),
D x = 1 - x^2 + beta*T*Z, D T = -(l/2) T, D nu_k = nu_{k+1}, D w_k = w_{k+1}; everything truncated at eps^1.
Profile: the lane's stratum (h_F = 1): hFF = hFFF = 3, lFF = m/3, lGG = -m/3, all other profiles 0, m = mFFF free.
Checks: (1) eps^0 part of all 13 rows vanishes identically in x and m (the stratum kills every face on the
trajectory); (2) the lane's 9 rows give a 9x9 matrix in columns nu0..2, w0..3, beta*tau, m*beta*tau, with
determinant a nonzero polynomial in x; (3) the rank of all 26 forms (13 rows and their D) over Q(x, m)."""
import sys, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
import sympy as sp

t0 = time.time()
x, eps, tau, beta, m, A = sp.symbols("x eps tau beta m A")
NJ = 9
nu = sp.symbols("nu0:%d" % (NJ + 2)); w = sp.symbols("w0:%d" % (NJ + 2))
def trunc(f):
    f = sp.expand(f)
    return sp.expand(f.coeff(eps, 0) + eps * f.coeff(eps, 1))
def D(f, Aval):
    l = sp.Rational(4, 3) * x + eps * nu[0]
    out = sp.diff(f, x) * (1 - x**2 + beta * eps * tau * (Aval + eps * w[0])) + sp.diff(f, tau) * (-l / 2 * tau)
    out += sum(sp.diff(f, nu[k]) * nu[k + 1] + sp.diff(f, w[k]) * w[k + 1] for k in range(NJ + 1))
    return trunc(out)
layers = {}
for ln in (REPO / "swarm/X83/review/own_layers_v5.txt").read_text().splitlines():
    key, e0, f0, f1 = ln.split("|")
    layers[key] = (sp.sympify(f0), sp.sympify(f1))
prof = {"hFF": 3, "hFFF": 3, "lFF": m / 3, "lGG": -m / 3, "mFFF": m}
for p in "hFFFF omF omG lFG mFFG mFGG mGGG".split(): prof[p] = 0
results = {}
for Aval in (2, -2):
    xj = [x]
    for k in range(NJ): xj.append(D(xj[-1], Aval))
    sub = {sp.Symbol("x0"): x, sp.Symbol("h"): 1, sp.Symbol("b"): beta}
    sub.update({sp.Symbol(k): v for k, v in prof.items()})
    for k in range(NJ):
        sub[sp.Symbol(f"l{k}")] = sp.Rational(4, 3) * xj[k] + eps * nu[k]
        sub[sp.Symbol(f"Z{k}")] = (Aval if k == 0 else 0) + eps * w[k]
    forms = {}
    for key, (f0, f1) in layers.items():
        row = trunc(f0.xreplace(sub) + eps * tau * f1.xreplace(sub))
        assert sp.expand(row.coeff(eps, 0)) == 0, (key, "eps^0 part does not vanish")
        forms[(key, 0)] = row
        forms[(key, 1)] = D(row, Aval)
    lin = {k: sp.expand(f.coeff(eps, 1)) for k, f in forms.items()}
    allvars = sorted(set().union(*[f.free_symbols for f in lin.values()]) - {x, beta, m}, key=str)
    print("A =", Aval, ": all eps^0 parts vanish; unknowns in the 26 first-order forms:", allvars, flush=True)
    for k, f in lin.items():   # tau enters with beta only
        ct = sp.expand(f.coeff(tau))
        assert sp.expand(ct - beta * sp.expand(ct / beta)) == 0 and not sp.expand(ct / beta).has(beta), k
    sel = [("C3", 0), ("C3", 1), ("L4_W11", 0), ("L4_W11", 1), ("W30", 0), ("W30", 1), ("W31", 0), ("H30", 0), ("H30", 1)]
    cols = [nu[0], nu[1], nu[2], w[0], w[1], w[2], w[3]]
    Mrows = []
    for k in sel:
        f = lin[k]
        assert set(f.free_symbols) - {x, beta, m} <= set(cols) | {tau}, (k, f.free_symbols)
        ct = sp.expand(f.coeff(tau) / beta)
        row = [sp.expand(f.coeff(c)) for c in cols] + [ct.coeff(m, 0), ct.coeff(m, 1)]
        assert all(not r.has(m) for r in row) and sp.Poly(ct, m).degree() <= 1, k
        Mrows.append(row)
    from sympy.polys.matrices import DomainMatrix
    dM = DomainMatrix.from_list_sympy(9, 9, Mrows).convert_to(sp.QQ[x])
    det = sp.factor(sp.QQ[x].to_sympy(dM.det()))
    print("A =", Aval, ": 9x9 determinant (columns nu0..2, w0..3, beta*tau, m*beta*tau) =", det, flush=True)
    print("   value at x = 2:", det.subs(x, 2), flush=True)
    # without splitting the tau column: rank over Q(x, m) of all 26 forms in all their unknowns
    cols_all = [c for c in allvars]
    Mall = sp.Matrix([[sp.expand(lin[k].coeff(c)) for c in cols_all] for k in lin])
    rk = DomainMatrix.from_list_sympy(Mall.rows, Mall.cols, Mall.subs({x: sp.Rational(7, 3), m: sp.Rational(5, 11), beta: 1}).tolist()).convert_to(sp.QQ).rank()
    print("A =", Aval, ": %d unknowns, rank of the 26 forms at x = 7/3, m = 5/11, beta = 1: %d" % (len(cols_all), rk), flush=True)
print("time %.1f s" % (time.time() - t0))
