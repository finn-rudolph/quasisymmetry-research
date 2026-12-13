"""Referee audit of X155, starting with the Gram matrix in (P,X,D).
No lane imports. Greek lambda is just a formal grading variable.
From the repo root use SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X155 swarm/X155/review/frame.py
"""
import sympy as sp

def equal(left, right=0):
    diff = sp.expand(left-right)
    if diff != 0:
        diff = sp.cancel(diff)
        if diff != 0:
            raise ArithmeticError(diff)

def report(msg):
    print(msg, flush=True)

l,rho,k,t,q,z,A,Ap,D = sp.symbols("l rho k t q z A Ap D")
y,d,u,e,s,w,h,r = state = sp.symbols("y d u e s w h r")
b=1/(l*rho)
L=A/b
om=L/rho**2
eta=L*om
g=-q-t
Ip=l/rho
scale=l*k
# P,X on scalars. Higher unspecified derivatives are kept formal. For
# linear expressions, D acts by multiplication and P differentiates
# coefficients exactly as T does.
def deriv(F,table,prefix):
    result=0
    for symbol in F.free_symbols:
        if symbol not in table:
            table[symbol]=sp.Symbol(prefix+'_'+symbol.name)
        if table[symbol]!=0:
            result+=F.diff(symbol)*table[symbol]
    return sp.expand(result)

Py,Pu,Pe,Ps,Xy,Xd,Xe,Xs,Xh=sp.symbols('Py Pu Pe Ps Xy Xd Xe Xs Xh')
# Use raw variables Xs, Xh throughout prolongation. No inverse of A.
pjet={D:0,l:q*l,rho:t*rho,A:0,Ap:0,y:Py,d:e,u:Pu,e:Pe,s:Ps,h:0}
xjet={D:0,rho:l*z*rho,A:Ap,y:Xy,d:Xd,u:s+l/rho**2*D*d,e:Xe,s:Xs,h:Xh}
def P(F): return deriv(F,pjet,'p')
def X(F): return deriv(F,xjet,'x')
m=X(om)-scale*om
# Components of v in P,X,D. These three fields have volume up to sign
# l*rho. Their only nonzero bracket is [X,P]=scale*P+m*D.
v=sp.Matrix([y-L*u,d/l,u-om*(y-L*u)])
metric=sp.Matrix([[1+eta,0,L],[0,l*l,0],[L,0,rho*rho]])
bracket=sp.Matrix([scale,0,m])
ad=sp.Matrix.hstack(v[1]*bracket-v.applyfunc(P),
                     -v[0]*bracket-v.applyfunc(X),-D*v)
def adv(F):
    return sp.expand(v[0]*P(F)+v[1]*X(F))
lie=metric.applyfunc(adv)-ad.T*metric-metric*ad
# B=bP, dpsi=(0,1,0). Divergence via Lie derivative of volume.
residuals=list(b*lie[:,0]+sp.Matrix([0,h,0]))+[adv(l*rho)/(l*rho)-sp.trace(ad)]
matrix,right=sp.linear_eq_to_matrix([sp.expand(F) for F in residuals],Py,Pu,Xy,Xd)
equal(matrix.det()**2,4*b**6*rho**4/l**2)
pjet[y],pjet[u],xjet[y],xjet[d]=map(sp.cancel,matrix.inv()*right)
a=y-L*u
Q=t*a+z*d+D*u
equal(P(a)-om*D*a,k*d+eta*Q)
equal(P(u)-om*D*u,-D*a/rho**2-2*om*Q)
equal(X(d),-l*(q*a+(1+eta)*Q))
equal(X(a),l*(-e-k*a+q*d-rho*h)-L*X(u))
report("brackets, Lie derivatives and volume give the four departure equations")

def curl(F):
    return sp.expand(X(P(F))-P(X(F))-scale*P(F)-m*D*F)
def eliminate(F,unknown):
    coeff=F.diff(unknown)
    value=sp.expand(-F.subs(unknown,0)/coeff)
    equal(F.subs(unknown,value))
    return value

pjet[e]=eliminate(curl(y),Pe)
xjet[e]=eliminate(curl(d),Xe)
pjet[s]=eliminate(curl(u),Ps)
# Low modes with Xu unshifted. Extract U=A Xu without division.
s0=X(u)
low={y:0,d:0,e:0}
U=sp.Symbol("U")
def limit(F,coef):
    equal(F.diff(s),A*coef)
    return sp.expand((F.subs(s,0)+coef*U).subs(low).subs(A,0))
equal(limit(P(e),rho*(g-eta*t)),k*D*u+rho*g*(h+U))
equal(limit(P(s0)-om*D*s0,2*om*t/b-Ip*D),Ip*D*(h-U-2*Ap*u))
report("joining rows for Pe and T(Xu), retaining U and h, agree")
# Keep the independent derivative symbols to test that the proposed new
# expressions are polynomial consequences even at A=0.
def closed(F,first,second):
    equal(F.diff(Xs),first*A)
    equal(F.diff(Xh),first+second*A)
    result=sp.expand(F.subs({Xs:0,Xh:0})+first*w+second*r)
    equal(result.subs({w:Xh+A*Xs,r:A*Xh}),F)
    return result
def PX(F):
    return X(P(F))-scale*P(F)-m*D*F
H=rho*(g-eta*t)
pu=2*eta*t
pjet[w]=closed(sp.expand(PX(h)+A*PX(s)),pu,
               P(s).diff(h)-2*A*t*Ip**2*rho**2)
pjet[r]=closed(sp.expand(A*PX(h)),0,0)
row=closed(curl(e),H,0)
report("Pw, Pr, [X,P] on e close with no division by A")
# Take the two highest powers directly under the grading by lambda.
vlam=sp.Symbol('lambda')
weights=[0,1,1,2,3,5,1,3]
grading={j:j*vlam**i for j,i in zip(state,weights)}
grading[D]=vlam**2
def parts(expr,bound):
    poly=sp.Poly(expr.xreplace(grading),vlam)
    if poly.degree()>bound:
        raise ArithmeticError((poly.degree(),bound))
    return poly.nth(bound),poly.nth(bound-1)
head,sub=zip(*(parts(P(V),wt+1) for V,wt in zip(state,weights)))
top,second=parts(row,5)
B0=-rho**-2
c=-l
beta=k-eta*z
J=beta*(1+eta)
chi=c*H
f=c*(1+eta)
Cd=c*B0*(pu-2*(q-t))
Vu=B0*(X(L)+scale*L)-2*om*z*f-m
for term,want in zip(head, [beta*d+A*chi*u,e,B0*y,A*chi*B0*d+J*u+A*H*s,0,0,0,0]):
    equal(term,want)
for term,want in zip(sub[4:], [
    Cd*d+Vu*u+pu*s+Ip*h,
    A*(Vu*c*B0*d+Cd*f*u+(Vu-m)*s)+pu*w+Ip*r,0,-A*m*h]):
    equal(term,want)
equal(top,J*s+H*w)
equal(second,(-P(f*B0)-(P(f)+f*pu)*B0)*y+(-4*m-Vu)*e)
# Recompute the whole first prolonged row BEFORE extracting its leading part.
nextrow=parts(P(row),5)[0]
fast=nextrow.subs({s:0,w:0,h:0,r:0})
shear=q-t+eta*q/(1+eta)
equal(fast,-4*(f*B0*shear*(beta*d+A*chi*u)+m*(A*chi*B0*d+J*u)))
report("graded leading blocks, two constraint terms and first prolonged fast row agree")
# On the slow graph evaluate the ACTUAL s,w rows scaled by Delta.
delta=beta*J-A**2*chi**2*B0
lift={y:0,e:0,d:A**2*chi*H,u:-A*beta*H,s:delta,w:0,h:0,r:0}
for term in head:
    equal(term.xreplace(lift))
equal(J*(sub[4].xreplace(lift)-pu*delta)+H*(sub[5].xreplace(lift)+A*m*delta))
report("kernel and reduced two-row cancellation agree")

# Normal variation of rho*g/k on a poloidal join using force balance.
C0,C1,Pi=sp.symbols("C0 C1 Pi")
U0=C0/rho
Dk=sp.Symbol("Dk")
tz=k*z-t**2
Nk=-(U0*(Dk-t*k)+tz)+k**2+q**2
Ng=Dk-(t-g)*Pi+k*g+q*(k-Pi)
res=sp.expand(Ng-U0*Nk+U0*z*k-b*C1*k).subs(q,-U0*k-t)
equal(res,(1+U0**2)*Dk-((1+3*U0**2)*t-2*U0*z+b*C1-2*U0*Pi)*k
      -U0*(1+U0**2)*k**2-2*U0*t**2)
report("normal variation gives the inflection equation")
