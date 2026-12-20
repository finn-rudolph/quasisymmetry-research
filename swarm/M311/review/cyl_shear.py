"""M311: linear-level test of Theorem 1, case 2 (rational S with shear), on the force-free cylinder, exact over Q(i).

Same equations as cyl_kernel.py, but lam0 = 7/10 instead of the shearless 4/5: the harmonic (m, kz) = ell (1, -1/2)
is still resonant at r = 1 (Bt(1) = 1/2, Bz(1) = 1), now with F = k.B ~ x (shear). Prediction of Theorem 1
(linearised, harmonic ell != 0): no admissible mode. Admissible means b = O(x) (same trace) and xi_r = b_r/(iF)
vanishing on S, i.e. b_r = O(x^2). For each lam1 and kmin = 1..4 we print the free low-order parameters and the
coefficients [x^1] b_r, [x^2] b_r of the general solution.
"""
import sympy as sp
x = sp.symbols('x'); I = sp.I
N = 11
Bt0, Bz0 = sp.Rational(1, 2), sp.Integer(1)
lam0 = sp.Rational(7, 10)

def background(lam):
    L = sp.Poly(lam, x).all_coeffs()[::-1] + [0]*(N + 8)
    Bt = [Bt0]; Bz = [Bz0]
    for n in range(N + 6):
        s = sum(L[j]*Bz[n-j] for j in range(n+1)) + sum(L[j]*Bz[n-1-j] for j in range(n))
        Bt.append((s - Bt[n] - n*Bt[n])/(n + 1))
        Bz.append(-sum(L[j]*Bt[n-j] for j in range(n+1))/(n + 1))
    return sum(c*x**i for i, c in enumerate(Bt)), sum(c*x**i for i, c in enumerate(Bz))

def kernel(lam, m, kz, kmin, low=4):
    BtS, BzS = background(lam)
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
    free = sorted(map(str, set().union(*[sp.sympify(v).free_symbols for v in lowvals])))
    brs = [sp.simplify(sp.expand(br).subs(dict(zip(cs, s))).coeff(x, j)) for j in (1, 2)]
    return F, free, brs

admissible_modes = 0
for l1 in [sp.Rational(-1, 3), sp.Rational(-48, 125), sp.Rational(1, 7), sp.Rational(2, 1)]:
    lam = lam0 + l1*x
    for ell in (1, 2):
        m, kz = ell, ell*sp.Rational(-1, 2)
        for kmin in (1, 2, 3, 4):
            F, free, brs = kernel(lam, m, kz, kmin)
            if kmin == 1:
                print(f'lam1 = {l1}, ell = {ell}: r*F series = {sp.series(F, x, 0, 3).removeO()}', flush=True)
            adm = len(free) > 0 and brs[0] == 0
            admissible_modes += int(adm)
            print(f'   b=O(x^{kmin}): free low-order parameters {free};  [x^1]b_r, [x^2]b_r = {brs}', flush=True)
print('FINAL: number of (lam1, ell, kmin) with an admissible mode (b_r = O(x^2)):', admissible_modes, flush=True)
