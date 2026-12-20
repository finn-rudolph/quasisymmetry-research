"""M311: indicial exponents of the linearised cylinder operator at rho = 12 (lam1 = -48/125) for harmonics
ell = 1..6, exact over Q(i). Same equations as cyl_kernel.py (harmonic (m, kz) = ell (1, -1/2)).
For each ell and kmin = 1..6, count the free low-order parameters of power-series solutions with b = O(x^kmin).
A single admissible exponent n = 3 (the (E_3) resonance) shows as: 1 free parameter for kmin <= 3, 0 for kmin >= 4.
This supports the step 'single indicial exponent k for every harmonic' of the heuristic in proof.md 7.1.
"""
import sympy as sp
x = sp.symbols('x'); I = sp.I
N = 13
Bt0, Bz0 = sp.Rational(1, 2), sp.Integer(1)
lam0 = 2*Bt0/(1 + Bt0**2)
lam1 = sp.Rational(-48, 125)

def background(lam):
    L = sp.Poly(lam, x).all_coeffs()[::-1] + [0]*(N + 8)
    Bt = [Bt0]; Bz = [Bz0]
    for n in range(N + 6):
        s = sum(L[j]*Bz[n-j] for j in range(n+1)) + sum(L[j]*Bz[n-1-j] for j in range(n))
        Bt.append((s - Bt[n] - n*Bt[n])/(n + 1))
        Bz.append(-sum(L[j]*Bt[n-j] for j in range(n+1))/(n + 1))
    return sum(c*x**i for i, c in enumerate(Bt)), sum(c*x**i for i, c in enumerate(Bz))

lam = lam0 + lam1*x
BtS, BzS = background(lam)

def kernel(m, kz, kmin, low=4):
    r = 1 + x
    F = sp.expand(m*BtS + kz*BzS*r)
    lp = sp.diff(lam, x)
    cs = []; b = []; lowc = []
    for c in 'rtz':
        co = sp.symbols(f'{c}{kmin}:{N+1}'); cs += co; lowc += co[:low]
        b.append(sum(co[j-kmin]*x**j for j in range(kmin, N+1)))
    br, bt, bz = b
    curl = [I*m*bz - I*kz*r*bt, r*(I*kz*br - sp.diff(bz, x)), sp.diff(r*bt, x) - I*m*br]
    Bv = [0, BtS, BzS]; eqs = []
    for i in range(3):
        e = sp.expand(F*(curl[i] - r*lam*b[i]) - I*lp*br*Bv[i]*r**2)
        eqs += [e.coeff(x, j) for j in range(0, N)]
    div = sp.expand(sp.diff(r*br, x) + I*m*bt + I*kz*r*bz)
    eqs += [div.coeff(x, j) for j in range(0, N)]
    (s,) = sp.linsolve(eqs, cs)
    lowvals = [s[cs.index(c)] for c in lowc]
    return len(set().union(*[sp.sympify(v).free_symbols for v in lowvals]))

print('rho = 12, lam1 =', lam1, ', N =', N, flush=True)
allok = True
for ell in range(1, 7):
    m, kz = ell, ell*sp.Rational(-1, 2)
    counts = [kernel(m, kz, kmin) for kmin in range(1, 7)]
    ok = counts == [1, 1, 1, 0, 0, 0]
    allok = allok and ok
    print(f'ell = {ell}: free low-order parameters for b = O(x^1..x^6): {counts}  single exponent 3: {ok}', flush=True)
print('FINAL: single admissible exponent n = 3 for ell = 1..6:', allok, flush=True)
