"""Exact identities for constant T, in Theorem B."""
import sympy as sp
from jet import export,head
from algebraicity import send

def main():
    r,fs=export(free=True)
    g=r.g
    x,p,w,j,t,n,k,ki,I,b20,b02,b11,pp=(g[s] for s in "x p w j T0 nu k ki I2 b20 b02 b11 pp".split())
    h=ki**2
    d=2-4*b20+2*b02-pp
    f=-1+2*b20-4*b02-pp
    G=p*p+t*t
    q=(8*n*n*h*h*G+h*(n*n*d-12*n*t*G-8*n*I*G+4*n*t*(I*I+w)-12*n*b11*p)
       +k*k*(n*n*f+6*n*x*b11+d*x*x-6*x*p+2*w)
       +2*n*n*(G-I*I)-4*n*t*(1+d)+4*n*I-4*x*p*(G-I*I+w)
       +12*x*t*b11-16*p*p*w+8*p*j+8*w*w-2*pp)
    sub={f'T{i}':r.zero for i in range(1,11)}
    assert q==3*send(r,fs["Q2"],**sub),q-3*send(r,fs["Q2"],**sub)
    print("Q2 identity checked with all constants")
    # Leading parts at k=0, x,p=O(k^-2).
    weights=dict(ki=1,k=-1,x=2,p=2,w=4,j=6,**{f'p{i}':2*(i+1) for i in range(3,11)})
    A,B,N=sp.symbols("A B n")
    env=dict(ki=1,k=1,nu=N,ni=1/N,x=A*N,p=(A+B)*N)
    for i,name in enumerate(['w','j']+[f'p{d}' for d in range(3,11)],start=1):
        env[name]=(A+B)*N*(-2*B*N)**i*sp.factorial(i)
    faces=[]
    for name in ['Q2','C32','Q3']:
        degree,part=head(r,send(r,fs[name],**sub),**weights)
        value=sp.factor(sp.sympify(str(part),locals=env).subs(B,(1-A*A)/(2*A)))
        print("zero face",name,degree,value)
        val=sp.Poly(sp.fraction(value)[0],A,domain=sp.QQ.frac_field(N)).monic()
        faces.append(val)
    common=faces[0]
    for f in faces[1:]: common=common.gcd(f)
    print("gcd",common.as_expr())
    assert common.as_expr()==A**4+2*A**2+1
    # Candidate lift, independent of profile constants
    P,T,U,Z=sp.symbols('p t nu Z')
    x=P/2+U*Z*P/(T*(P*P+T*T))
    W=U**2+2*U*T*Z/(P*P+T*T)-U**2*Z**2/(P*P+T*T)**2
    w=(P*P+T*T)*(1-x/P)
    assert sp.cancel(sp.diff(x,P)*w-x*x-W-(T**3-4*U**2*T-8*U*Z)/(4*T))==0
    assert sp.cancel(w.subs(Z,T*(T*T-4*U*U)/(8*U))-P*P/2-3*T*T/8-U*U/2)==0
    print("Riccati and p' identities checked")
if __name__=='__main__':main()
