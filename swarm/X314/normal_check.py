"""Normal-frame expansion with exact truncated polynomial series."""
import sympy as sp
from sympy.polys.rings import ring
import traceback
import sys
class Series:
    """Truncated series over a sparse rational polynomial ring."""
    length=6
    R=None
    def __init__(self,a):
        self.j=a if isinstance(a,list) else [self.R(a)]+[self.R.zero]*(self.length-1)
    def __getitem__(self,i):return self.j[i]
    def __setitem__(self,i,x):self.j[i]=x
    def __add__(self,other):
        if not isinstance(other,Series):other=Series(other)
        return Series([x+y for x,y in zip(self.j,other.j)])
    __radd__=__add__
    def __neg__(self):return Series([-x for x in self.j])
    def __sub__(self,other):return self+(-other)
    def __rsub__(self,other):return other+(-self)
    def __mul__(self,other):
        if not isinstance(other,Series):return Series([x*other for x in self.j])
        return Series([sum((self.j[i]*other.j[k-i] for i in range(k+1)),self.R.zero) for k in range(self.length)])
    __rmul__=__mul__
    def inv(self):
        if self.j[0]!=self.R.one:raise ValueError("not a principal unit")
        z=Series(1)
        for k in range(1,self.length):
            z[k]=-sum((self.j[i]*z.j[k-i] for i in range(1,k+1)),self.R.zero)
        return z

def jets():
    R,t,u,m,N=ring("t,u,m,N",sp.QQ)
    Series.R=R
    X=Series(1)
    Y=Series(0)
    A=Series(m*t)
    Z=Series(t+1)
    e=m*m*t*t+(1+N)*(t+1)**2
    for i in range(Series.length):
        n=X*X+Y*Y
        D=X*X-Y*Y
        P=X*Y
        p=P*m+1
        H=p.inv()
        V=A*D+P*(t-u)
        B=X*X*t-Y*Y*u
        E=e-Z*Z*N-(1+n*N)*Z*H
        Ap=(E-2*A*A*n+2*A*P*(t+u)-B*(t-u))*D.inv()
        W=-2*Ap*P*p*p+V*p-n*B*m
        if i+1<Series.length:
            for a,f in [(X,A*X-Y*u),(Y,X*t-A*Y),(A,Ap),(Z,V*H)]:
                a[i+1]=f[i]/(i+1)
    return W.j

def verify(label, expression):
    if sp.cancel(expression)!=0:
        raise ValueError(f"{label} failed, residue {expression}")
    print(label, "passed")

def main():
    vals=jets()
    t,u,m,N,M=sp.symbols('t u m N M')
    verify("order zero",vals[0].as_expr())
    h=sp.factor(vals[1].as_expr())
    uv=M*t-M+N+N/(2*t)-N/(2*t**2)-sp.Rational(1,2)+1/(2*t)
    verify("order one",h+2*t**2*(u-uv.subs(M,m*m)))
    print("u =",uv)
    out=[]
    for i,v in enumerate(vals[2:],start=2):
        # Even orders have one factor of m. It is nonzero.
        f=0
        for (a,b,c,d),coef in v.items():
            if c%2!=(i-1)%2:raise ValueError("parity")
            f+=sp.QQ.to_sympy(coef)*t**a*u**b*M**(c//2)*N**d
        g=sp.factor(sp.cancel(f.subs(u,uv)))
        if i==2:
            num=-4*N*t**3+3*N*t**2+N*t-N+10*t**3-4*t**2+t
            mv=num/(2*t**2*(t+1))
            verify("order two",g-(num-2*t**2*(t+1)*M)/2)
            verify("order two exceptional t=-1",g.subs(t,-1)-5*(N-3)/2)
            print("M =",mv)
        else:
            if i==3:
                verify("order three at t=-1,N=3",g.subs({t:-1,N:3})-3*M)
            num,den=sp.fraction(sp.cancel(g.subs(M,mv)))
            # The only variable denominators allowed are t and t+1.
            for fac,_ex in sp.factor_list(den)[1]:
                if fac not in (t,t+1):raise ValueError(f"unknown denominator {fac}")
            print("order",i,"degree in N",sp.degree(num,N),"denominator",den)
            out.append(num)
    p,q,r=out
    g=sp.Poly(sp.gcd(sp.resultant(p,q,N),sp.resultant(p,r,N)),t).monic().as_expr()
    print("monic gcd of resultants =",sp.factor(g))
    verify("common t roots",g-t**6*(t-3)*(t+1)**3)
    h=sp.Poly(sp.gcd(sp.gcd(p.subs(t,3),q.subs(t,3)),r.subs(t,3)),N).monic().as_expr()
    print("monic gcd at t=3 =",h)
    verify("common N roots at t=3",h-N+3)
    verify("M at t=N=3",mv.subs({t:3,N:3}))
    print("No common jet with t*m nonzero. All identities passed over Q.")
if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
