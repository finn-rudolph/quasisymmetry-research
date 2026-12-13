"""Exact coefficients of the hyperbolic rate test. Symbols are independent
arclength jets of nu and g=nu*torsion, not a magnetic expansion."""
import sys
import sympy as sp

def terms(label,L):
    print(label,sp.factor(L),flush=True)

def rates():
    h,s=sp.symbols("h s")
    n=sp.symbols("u0:8")
    g=sp.symbols("g0:8")
    def D(f):
        return sum(sp.diff(f,a)*b for v in (n,g) for a,b in zip(v,v[1:]))
    u=n[0]
    x=-n[1]/(2*u)
    y=g[0]/u
    w=1/u
    r=(x-h)**2+y**2
    R=sp.expand(u*(2*D(r+w/4)+2*h*w-h*r))
    assert sp.cancel(R.coeff(h,3)+u)==0
    assert sp.cancel(R.coeff(h,2)+n[1])==0
    t=2*g[1]-2*h*s
    tt=2*g[2]-2*h*t
    U=u*u
    def wronskian(U,R):
        a,b,c=D(U),D(D(U))+2*s*s,D(D(D(U)))+6*s*t
        return sp.expand((t*c-tt*b)*D(R)+(tt*a-s*c)*D(D(R))+(s*b-t*a)*D(D(D(R))))
    W=wronskian(U,R)
    W5=sp.factor(W.coeff(h,5))
    assert sp.degree(W,h)==5 and sp.degree(W,s)==3
    terms('W5',W5)
    assert sp.expand(W5+4*n[1]*s*(4*s*s-2*n[1]**2))==0
    # A shift by the formal solution removes the top three degrees at s=0.
    s0=g[1]/h-g[2]/(2*h**2)+g[3]/(4*h**3)-g[4]/(8*h**4)
    assert sp.degree(sp.expand(W.subs(s,s0)*h**12),h)<=14
    Wc=sp.expand(W.subs({a:0 for a in n[1:]}))
    assert sp.degree(Wc,h)==3 and sp.degree(Wc,s)==3
    v=sp.Symbol('v')
    cv=sp.expand(Wc.subs(s,v/h))
    lead=cv.coeff(h,0)
    terms('W(h,v/h) limit, u constant',lead)
    assert sp.simplify(sp.limit(cv,h,sp.oo)-lead)==0
    expect=-2*v*D(u*y**2).subs(n[1],0)*(12*g[1]**2-20*g[1]*v+8*v**2)
    assert sp.expand(lead-expect)==0
    print('PASS rate symbols')
    # The integrated trace. f=w^(-1/4), hence f prime/f=-x/2.
    X=sp.Symbol("x")
    a=sp.expand(h*X-2*h*h-w-8*y*y-X*(4*X**3/3-2*h*X**2)/(2*X**2))
    assert sp.expand(a+2*(X-3*h/2)**2/3+h*h/2+w+8*y*y)==0
    print('PASS weight completion')
if __name__=='__main__':
    try:
        rates()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
