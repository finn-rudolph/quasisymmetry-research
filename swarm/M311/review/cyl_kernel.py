"""M311 check of the leading-order theory of case 3 (proof.md §5) on a force-free cylinder, exact over Q.

Background: B=(0,Bt(r),Bz(r)), curl B = lam(r) B, lam = lam0 + lam1 x (x = r - 1), resonant and shearless at
r = 1 for the harmonic exp(i(m theta + kz z)), m = 1, kz = -1/2: F = k.B = m Bt/r + kz Bz has F(0) = F'(0) = 0
(Bt(1) = 1/2, Bz(1) = 1, lam0 = 4/5).  Linearised force-free perturbation with the SAME lambda profile
lam(psi) (as in brief/slab_kernel.py): F (curl b - lam b) - i lam' b_r B = 0, div b = 0, xi_r = b_r/(i F).

Prediction of proof.md §5 (leading order, linear in the tilt): a solution with tilt xi_r ~ x^{j0} exists iff
rho := Lambda_1 qbar / iota_2 = (j0+1)(j0+2), where here rho = 2 lam1 A/(lam1 A + G), A = 5/4, G = 2/5.
  rho = 6  (j0 = 1, b = O(x^2)):  lam1 = -12/25
  rho = 12 (j0 = 2, b = O(x^3)):  lam1 = -48/125
  rho = 20 (j0 = 3, b = O(x^4)):  lam1 = -40/105 * ... computed below
At other lam1 there is no power-series solution with b = O(x) and b != 0 (j0 = 0 needs rho = 2: impossible here).
We count free low-order coefficients as in brief/slab_kernel.py, and print the leading coefficient of b_r.
"""
import sys
import sympy as sp
x = sp.symbols('x'); I = sp.I
N = 11
# harmonic: (m, kz) = ell*(1, -1/2); ell = 1 by default, ell = 2 via argv (the same resonant surface)
ell = int(sys.argv[1]) if len(sys.argv) > 1 else 1
m, kz = ell, ell*sp.Rational(-1, 2)
print('harmonic ell =', ell, ' (m, kz) =', (m, kz), flush=True)
Bt0, Bz0 = sp.Rational(1, 2), sp.Integer(1)
lam0 = 2*Bt0/(1 + Bt0**2)          # shearless: F'(0) = 0
A = (Bt0**2 + Bz0**2)/Bz0**2       # |B|^2/(r Bz^2) at r = 1
u0 = Bt0/Bz0
dQ = (-2*Bt0**2*Bz0**2 - (Bt0**2+Bz0**2)*Bz0**2 + 2*lam0*(Bt0**2+Bz0**2)*Bt0*Bz0)/Bz0**4
G = lam0*dQ + 2*u0
def lam1_for(rho):                  # rho = 2 lam1 A/(lam1 A + G)
    return sp.nsimplify(rho*G/(A*(2 - rho)))

def background(lam):
    """Series for Bt, Bz in x: Bt' = lam Bz - Bt/r, Bz' = -lam Bt, r = 1 + x (multiply by r)."""
    L = sp.Poly(lam, x).all_coeffs()[::-1] + [0]*(N + 8)
    Bt = [Bt0]; Bz = [Bz0]
    for n in range(N + 6):
        # r Bt' = r lam Bz - Bt :  (n+1)Bt_{n+1} + n Bt_n = sum lam_j (Bz_{n-j} + Bz_{n-1-j}) - Bt_n
        s = sum(L[j]*Bz[n-j] for j in range(n+1)) + sum(L[j]*Bz[n-1-j] for j in range(n))
        btn1 = (s - Bt[n] - n*Bt[n])/(n + 1)
        bzn1 = -sum(L[j]*Bt[n-j] for j in range(n+1))/(n + 1)
        Bt.append(btn1); Bz.append(bzn1)
    return sum(c*x**i for i, c in enumerate(Bt)), sum(c*x**i for i, c in enumerate(Bz))

def kernel(lam, kmin, low=4):
    Bt, Bz = background(lam)
    r = 1 + x
    F = sp.expand(m*Bt + kz*Bz*r)          # = r * (k.B)
    lp = sp.diff(lam, x)
    cs = []; b = []; lowc = []
    for c in 'rtz':
        co = sp.symbols(f'{c}{kmin}:{N+1}'); cs += co; lowc += co[:low]
        b.append(sum(co[j-kmin]*x**j for j in range(kmin, N+1)))
    br, bt, bz = b
    # r * curl b
    curl = [I*m*bz - I*kz*r*bt, r*(I*kz*br - sp.diff(bz, x)), sp.diff(r*bt, x) - I*m*br]
    Bv = [0, Bt, Bz]; eqs = []
    for i in range(3):
        # r F (curl b - lam b) - i lam' b_r B r^2  (F here is r k.B, so multiply the B term by r)
        e = sp.expand(F*(curl[i] - r*lam*b[i]) - I*lp*br*Bv[i]*r**2)
        eqs += [e.coeff(x, j) for j in range(0, N)]
    div = sp.expand(sp.diff(r*br, x) + I*m*bt + I*kz*r*bz)
    eqs += [div.coeff(x, j) for j in range(0, N)]
    sol = sp.linsolve(eqs, cs)
    (s,) = sol
    lowvals = [s[cs.index(c)] for c in lowc]
    lowfree = set().union(*[sp.sympify(v).free_symbols for v in lowvals])
    lead_br = sp.simplify(s[cs.index(sp.Symbol(f'r{kmin+1}'))]) if kmin+1 <= N else None
    lead_br0 = sp.simplify(s[cs.index(sp.Symbol(f'r{kmin}'))])
    return len(lowfree), sorted(map(str, lowfree)), lead_br0, lead_br

Bt, Bz = background(lam0)
F = sp.expand(m*Bt + kz*Bz*(1 + x))
print('check F(0), F\'(0) at lam1=0:', F.coeff(x, 0), F.coeff(x, 1), flush=True)
print('A =', A, ' G =', G, flush=True)
cases = [('rho=6  (j0=1)', lam1_for(6)), ('rho=12 (j0=2)', lam1_for(12)), ('rho=20 (j0=3)', lam1_for(20)),
         ('generic lam1=-1/3', sp.Rational(-1, 3)), ('generic lam1=1/7', sp.Rational(1, 7))]
for name, l1 in cases:
    lam = lam0 + l1*x
    Bt, Bz = background(lam)
    F = sp.expand(m*Bt + kz*Bz*(1 + x))
    print(f'{name}: lam1 = {l1};  r*F series = {sp.series(F, x, 0, 4).removeO()}', flush=True)
    for kmin in (1, 2, 3, 4):
        d, fr, lb0, lb = kernel(lam, kmin)
        print(f'   b=O(x^{kmin}): free low-order parameters {d} {fr};  [x^{kmin}]b_r = {lb0},'
              f' [x^{kmin+1}]b_r = {lb}', flush=True)
