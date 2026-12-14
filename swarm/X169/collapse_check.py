"""Symbolic check of the second-order Laplacian source in collapse.md."""
import sympy as s
n,m,az,aw=s.symbols('n m az aw')
I=s.I
T=I*(n+m); Dz=az; Dw=aw; Ds=I*(Dz-Dw)
# Ordered product e(z)_n times l(w)_m. Div of xi2 from determinant.
div=4
# p=-2 e(T+i) L e_+ -2 l(T-i) A e_-.
divp=-4*(I*(m+1)+I*(n-1))
curlp=-4*I*(I*(m+1)-I*(n-1))
delta_g=8*I*(n-1)*I*(m+1)
curl=(curlp-2*div)/T
Delta=s.expand(T*divp-T**2*div+2*T*curl+(Dz+Dw+2)*div-Ds*curl+delta_g)
target=4*(2*(n+m)**2+4-2*n*m+4*(m-n)+2*(n*Dz+m*Dw)/(n+m))
if s.cancel(Delta-target)!=0:
    raise ValueError('quadratic general source')
Delta=s.cancel(Delta.subs({az:-n**2+2*n-2,aw:-m**2-2*m-2}))
print('quadratic, including all factors',Delta)
if Delta!=16*n*m:
    raise ValueError('quadratic kernel source')
for eps in [1,-1]:
    D=-n*n+2*eps*n
    delta=s.simplify((D+n*n-2)+2*eps*D/n)
    print('linear kappa coefficient',eps,delta)
    if delta!=2:
        raise ValueError('linear kernel source')
print('all checks passed')
