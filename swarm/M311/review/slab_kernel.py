"""First test for M311: linearised force-free slab at a sheared resonant surface S={x=0}.
Background B=(0,By,Bz)(x), curl B = lam(x) B (By'=lam Bz, Bz'=-lam By), lam=lam(psi), psi=x; exact series
over Q with By(0)=3/5, Bz(0)=4/5.  Perturbation b(x) e^{i(ky y+kz z)} with the SAME lam profile (nonzero
harmonic, so the profile change cannot enter): curl b = lam b - lam' xi_x B, b_x = i F xi_x, F = k.B.
Multiplied by F.  Count formal power-series solutions with b = O(x^kmin) to order N (kernel dimension
of the truncated linear system; the top orders are left free, so subtract those: we report the
dimension of the solution space restricted to the low coefficients)."""
import sympy as sp
x=sp.symbols('x'); I=sp.I
N=9
def background(lam):
    By=[sp.Rational(3,5)]; Bz=[sp.Rational(4,5)]
    L=sp.Poly(lam,x).all_coeffs()[::-1]+[0]*(N+5)
    for n in range(N+4):  # (n+1) By_{n+1} = sum lam_j Bz_{n-j}
        By.append(sum(L[j]*Bz[n-j] for j in range(n+1))/(n+1))
        Bz.append(-sum(L[j]*By[n-j] for j in range(n+1))/(n+1))
    return sum(c*x**i for i,c in enumerate(By)), sum(c*x**i for i,c in enumerate(Bz))
def kernel(lam, ky, kz, kmin, low=4):
    By,Bz=background(lam)
    F=sp.expand(ky*By+kz*Bz); lp=sp.diff(lam,x)
    cs=[]; b=[]; lowc=[]
    for c in 'xyz':
        co=sp.symbols(f'{c}{kmin}:{N+1}'); cs+=co; lowc+=co[:low]
        b.append(sum(co[j-kmin]*x**j for j in range(kmin,N+1)))
    bx,by,bz=b
    curl=[I*ky*bz-I*kz*by, I*kz*bx-sp.diff(bz,x), sp.diff(by,x)-I*ky*bx]
    Bv=[0,By,Bz]; eqs=[]
    for i in range(3):
        e=sp.expand(F*(curl[i]-lam*b[i]) - lp*I*bx*Bv[i])   # F*(lam(psi~)-lam)B = -lam' xi_x F B = i lam' b_x B moved left
        eqs+=[e.coeff(x,j) for j in range(0,N)]
    div=sp.expand(sp.diff(bx,x)+I*ky*by+I*kz*bz)
    eqs+=[div.coeff(x,j) for j in range(0,N)]
    sol=sp.linsolve(eqs,cs)
    (s,)=sol
    free=set().union(*[sp.sympify(v).free_symbols for v in s])
    lowvals=[s[cs.index(c)] for c in lowc]
    lowfree=set().union(*[sp.sympify(v).free_symbols for v in lowvals])
    return len(lowfree), sorted(map(str,lowfree))
ky,kz=sp.Rational(4,5),-sp.Rational(3,5)   # k.B(0)=0: resonant
cases={'resonant, sheared (lam0=1/2)':(sp.Rational(1,2)+sp.Rational(1,3)*x+sp.Rational(-2,7)*x**2,ky,kz),
       'nonresonant (k=(1,1))':(sp.Rational(1,2)+sp.Rational(1,3)*x+sp.Rational(-2,7)*x**2,1,1),
       'resonant, zero shear (lam0=0)':(sp.Rational(1,3)*x+sp.Rational(-2,7)*x**2,ky,kz)}
for name,(lam,a,c) in cases.items():
    for kmin in (0,1):
        d,fr=kernel(lam,a,c,kmin)
        print(f'{name:32s} b=O(x^{kmin}): free low-order parameters {d} {fr}',flush=True)
# order of the zero-shear solution
lam=sp.Rational(1,3)*x+sp.Rational(-2,7)*x**2
for kmin in (2,3):
    d,fr=kernel(lam,ky,kz,kmin)
    print(f'resonant, zero shear (lam0=0) b=O(x^{kmin}): free low-order parameters {d} {fr}',flush=True)
