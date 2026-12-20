"""M311: the shearless slab mode of brief/slab_kernel.py, with its displacement xi_x(0) read off.
Same background and equations as brief/slab_kernel.py (copied), exact over Q.  If xi_x(0) != 0 the mode moves
S: S stays invariant to first order but is not a level set of the perturbed label, so the mode does not share
the torus S in the sense of the problem (proof.md §6)."""
import sympy as sp
x = sp.symbols('x'); I = sp.I
N = 9
def background(lam):
    By = [sp.Rational(3, 5)]; Bz = [sp.Rational(4, 5)]
    L = sp.Poly(lam, x).all_coeffs()[::-1] + [0]*(N+5)
    for n in range(N+4):
        By.append(sum(L[j]*Bz[n-j] for j in range(n+1))/(n+1))
        Bz.append(-sum(L[j]*By[n-j] for j in range(n+1))/(n+1))
    return sum(c*x**i for i, c in enumerate(By)), sum(c*x**i for i, c in enumerate(Bz))
def kernel(lam, ky, kz, kmin, low=4):
    By, Bz = background(lam)
    F = sp.expand(ky*By+kz*Bz); lp = sp.diff(lam, x)
    cs = []; b = []; lowc = []
    for c in 'xyz':
        co = sp.symbols(f'{c}{kmin}:{N+1}'); cs += co; lowc += co[:low]
        b.append(sum(co[j-kmin]*x**j for j in range(kmin, N+1)))
    bx, by, bz = b
    curl = [I*ky*bz-I*kz*by, I*kz*bx-sp.diff(bz, x), sp.diff(by, x)-I*ky*bx]
    Bv = [0, By, Bz]; eqs = []
    for i in range(3):
        e = sp.expand(F*(curl[i]-lam*b[i]) - lp*I*bx*Bv[i])
        eqs += [e.coeff(x, j) for j in range(0, N)]
    div = sp.expand(sp.diff(bx, x)+I*ky*by+I*kz*bz)
    eqs += [div.coeff(x, j) for j in range(0, N)]
    (s,) = sp.linsolve(eqs, cs)
    lowvals = [s[cs.index(c)] for c in lowc]
    lowfree = set().union(*[sp.sympify(v).free_symbols for v in lowvals])
    lead = {str(c): sp.simplify(s[cs.index(c)]) for c in cs if str(c) in ('x1', 'x2', 'x3', 'y1', 'z1')}
    return len(lowfree), sorted(map(str, lowfree)), lead
ky, kz = sp.Rational(4, 5), -sp.Rational(3, 5)
lam = sp.Rational(1, 3)*x+sp.Rational(-2, 7)*x**2
By, Bz = background(lam); F = sp.expand(ky*By+kz*Bz)
print('F series:', sp.series(F, x, 0, 4).removeO(), flush=True)
d, fr, lead = kernel(lam, ky, kz, 1)
print('shearless b=O(x): free', d, fr, flush=True)
print('leading coefficients (in terms of the free parameter):', lead, flush=True)
print('xi_x(0) = [x^2]b_x / (i [x^2]F) =', sp.simplify(lead['x2']/(I*F.coeff(x, 2))), flush=True)
print('tangential [x^1] b_y, b_z =', lead['y1'], lead['z1'], flush=True)
