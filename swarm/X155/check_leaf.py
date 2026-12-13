"""Internal exact coefficient checks for one_leaf.md in a coordinate frame.

SW_MEM_GB=2 swarm/sw run X155 swarm/X155/check_leaf.py
Orthogonal flux coordinates x,theta,phi. X=partial_x and T=partial_theta/a.
For the induction Z stands for x^j, j>=1. In the initial case use j=0,
Z=1. A normalized residual with no negative powers of x or Z may be
read at x=Z=0 for every integer j>=1, in particular for j=1.
"""
import sympy as S

x,Z,j,a,b,rho,k,g,h,Ap,C,u,f = S.symbols('x Z j a b rho k g h Ap C u f')
a0,d0,u0,S0,V0,W0 = S.symbols('a0 d0 u0 S0 V0 W0')
v1 = S.symbols('v1')
l=1/(b*rho)
coord=(x,S.Symbol("theta"),S.Symbol("phi"))
Xrules={x:1,Z:j*Z/x,a:-l*k*a}
Trules={x:0,Z:0,b:a*b*g,C:0,f:0,u:0}
Drules={x:0,Z:0,a:0,b:0,rho:0}
def derivative(expr,slot):
    table=(Xrules,Trules,Drules)[slot]
    def rate(z):
        if z in table:
            return table[z]
        if z in (j,Ap):
            return 0
        return S.Symbol(str(coord[slot])+"_"+str(z))
    return sum(S.diff(expr,z)*rate(z) for z in expr.free_symbols)
def D(expr):
    return derivative(expr,2)
def T(expr):
    return derivative(expr,1)/a
def dx(expr):
    return derivative(expr,0)
def strain(K,B,Psi,defect):
    G=(l*l,a*a,rho*rho)
    E=[]
    for i in range(3):
        total=defect*derivative(Psi,i)
        for m in range(3):
            H=G[i]*derivative(K[i],m)+G[m]*derivative(K[m],i)
            if m==i:
                H+=sum(K[p]*derivative(G[i],p) for p in range(3))
            total+=H*B[m]
        E.append(total)
    return E
def check(label,expr,expected,base=False):
    if base:
        expr=expr.subs({j:0,Z:1})
    num,den=S.fraction(S.cancel(expr))
    assert S.Poly(den,x,Z).total_degree()==0,(label,"negative power",den)
    val=S.cancel(num.subs({x:0,Z:0})/den)
    assert S.cancel(val-expected)==0,(label,val,expected)
    print(label,"OK")
def div(K):
    vol=l*a*rho
    return sum(derivative(vol*K[p],p) for p in range(3))/vol

# Only the leading vanishing of the normal coefficients is used here.
K=(x*Z*d0,Z*a0/a,1+Z*u0)
B=(x*Z*V0,b/a,x*W0)
Psi=x+x*Z*S0
_,Et,Ep=strain(K,B,Psi,h*Z/x)
check("induction T first",Et/Z,2*a*b*T(a0))
check("induction R first",Ep/Z,b*(rho*rho*T(u0)+D(a0)))

for base in (True,False):
    # Leading azimuthal term f for initial speed and 1+x^j u otherwise.
    G=f if base else u
    prefix="initial " if base else "induction "
    pitch=Ap-C/f if base else Ap
    psi1=f if base else 1
    Psi=x*f+x*x*S0 if base else x+x*Z*u/(j+1)+x*x*Z*S0
    azimuth=f if base else 1+Z*u
    K=(-x*Z*D(G)/(j+1),x*Z*C/(b*a),azimuth+x*Z*v1)
    B=(x*x*Z*V0,b/a,x*pitch/rho**2)
    Ex,Et,Ep=strain(K,B,Psi,h*Z)
    check(prefix+"divergence",div(K)/Z,0,base)
    tang=sum(K[p]*derivative(Psi,p) for p in range(3))
    check(prefix+"tangency",tang/(x*Z),0,base)
    pairing=sum(K[p]*B[p]*G0 for p,G0 in enumerate((l*l,a*a,rho*rho)))
    check(prefix+"pairing",pairing/x,Ap*psi1,base)
    normal=C+h*f if base else (j+1)*C+j*Ap*u+h
    check(prefix+"normal",Ex/Z,normal,base)
    factor=1 if base else j+1
    check(prefix+"T second",Et/(x*Z),2*a*(-g*C+k*D(G)/(factor*rho)),base)
    last=b*rho*rho*T(v1)+D(C)+(2*pitch+(h if base else 0))*D(G)
    check(prefix+"R second",Ep/(x*Z),last,base)
print("all single-leaf coefficient checks passed")
