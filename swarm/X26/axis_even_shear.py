"""Triangular invariant-mode axis compatibility, exact degree four."""
import json
import sympy as s

x,y=s.symbols('x y')
a,g,u,w,e,f,h,j,k,l,ii,jj,pp,qq=s.symbols('a g u w e f h j k l ii jj pp qq')
R=1+x
psi=a*x*x/2+g*y*y/2+u*x**3/6+w*x*y*y/2+e*x**4/24+f*x*x*y*y/4+h*y**4/24+j*x**5/120+k*x**3*y*y/12+l*x*y**4/24
q=s.diff(psi,x);r=s.diff(psi,y)

def tr(expr,n):
    return s.Add(*(co*x**ix*y**iy for (ix,iy),co in s.Poly(s.expand(expr),x,y).terms() if ix+iy<=n))
def hom(expr,n):
    return s.Add(*(co*x**ix*y**iy for (ix,iy),co in s.Poly(s.expand(expr),x,y).terms() if ix+iy==n))

invI=tr(1-ii*psi+(ii**2-jj/2)*psi**2,5)
invI2=tr(invI**2,5)
invR=sum((-x)**v for v in range(6))
A=s.Integer(0);Z=x
steps=[]
for m in range(2,5):
    rhs=tr(R*invI2, m)*tr(r*r*s.diff(A,x)-q*r*(s.diff(A,y)+s.diff(Z,x))+q*q*s.diff(Z,y),m)
    am=hom(rhs,m)
    A=tr(A+am,m)
    hh=s.Symbol('h'+str(m))
    zm=s.integrate(hom(-s.diff(A,x)-tr(A*invR,m-1),m-1),y)+hh*x**m
    Z=tr(Z+zm,m)
    dr=tr(tr(q*(s.diff(A,y)+s.diff(Z,x))-2*r*s.diff(A,x),m)*tr(invI*invR,m),m)
    dz=tr(tr(-r*(s.diff(A,y)+s.diff(Z,x))+2*q*s.diff(Z,y),m)*tr(invI*invR,m),m)
    cc=hom(s.diff(dr,y)-s.diff(dz,x),m-1)
    target=s.Poly(cc,x,y).coeff_monomial(x**(m-2)*y)
    hv=s.solve(target,hh)[0]
    Z=s.expand(Z.subs(hh,hv))
    remainder=s.factor(cc.subs(hh,hv))
    steps.append({'degree':m,'h_coefficient':str(s.factor(hv)),'compatibility':str(remainder)})
    print('degree',m,'complete',flush=True)

# GS constraints at the axis through total degree three.
S=ii**2+jj+qq
relations={
    g:-a-ii-pp,
    w:a-u-2*pp,
    f:-e+u-2*a-S*a-2*pp,
    h:w-f-S*g,
    k:-j+e-3*u+6*a-S*u-6*qq*a,
    l:-k+f-w-S*w-2*qq*g,
}
def gs(expr):
    for var in [l,k,h,f,w,g]:
        expr=expr.subs(var,relations[var])
    return s.factor(expr)

res=s.Poly(remainder,x,y).coeff_monomial(y**3)
compact_H=(
    -2*g*l-3*g**3*e+(21*a*g**2-15*g**3)*f+(-9*a*g**2+2*w)*h
    +u*(-21*a**2*g**3+69*a*g**4-30*g**5-18*g**3+6*g**2*w)
    +ii*(-12*a**2*g**3+42*a*g**4+6*g**2*w)
    +w*(18*a**3*g**2-87*a**2*g**3+159*a*g**4+33*a*g**2-39*g**3)
    +w**2*(-18*a*g+42*g**2)
    -6*a**5*g**3+90*a**4*g**4-414*a**3*g**5+330*a**2*g**6
    -33*a**3*g**3+249*a**2*g**4-168*a*g**5-9*a*g**3)
assert s.expand(compact_H+6*g*res)==0
res_gs=gs(res)
assert s.simplify(s.diff(res_gs,j)-s.Rational(1,3))==0
cpar=s.Symbol('c')
solovev_res=s.factor(res.subs({a:8,g:2*cpar,u:24,w:4*cpar,e:24,
                             f:4*cpar,h:0,j:0,k:0,l:0,ii:0,jj:0}))
# Check the formulas used to specialize the exact force-balance residual.
IP=ii+(ii**2+jj)*psi  # sufficient through degree three
Pprime=pp+qq*psi
gs_res=tr(s.diff(psi,x,2)-tr(s.diff(psi,x)*invR,3)+s.diff(psi,y,2)+IP+R**2*Pprime,3)
assert gs(gs_res)==0
out={'arithmetic':'exact symbolic over Q(axis/profile coefficients)',
     'normalization':'R0=I0=1; psi axis value=0; even in z through degree 5; Z_R(axis)=1',
     'steps':steps,'first_even_obstruction':str(s.factor(res)),
     'first_even_obstruction_GS':str(res_gs),
     'Solovev_specialization':str(solovev_res),
     'GS_relations':{str(var):str(expr) for var,expr in relations.items()},
     'GS_residual_check':'zero through degree three'}
with open('swarm/X26/runs/axis_even_shear.json','w') as fobj:
    json.dump(out,fobj,indent=2)
print(json.dumps(out,indent=2))
