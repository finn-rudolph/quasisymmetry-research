"""Exact four-row certificate for the common centre wall. Run with swarm/sw."""
import sympy as sp
from maximal import layers, NAMES
from maximal_euler import a,b,w,P,r, symbols
from maximal_modes import A,B,C,D,T,moments

def verify():
    vals=symbols()
    rows=('C3','H30','W31','L4_W11')
    # Recheck pure cc/dd pieces, which are omitted in a mixed-symbol table.
    inp=dict(layers())
    for k in rows:
        f=inp[k][min(inp[k])]
        for sign in (1,-1):
            sy=0
            for ex,co in f.terms():
                indices=[]
                fac=sp.Rational(int(co.numerator),int(co.denominator))
                for key,e0 in zip(NAMES[2:],ex[2:]):
                    e=int(e0)
                    if not e: continue
                    if key[0] in 'sy':
                        j=int(key[1:] or 0)
                        indices.extend([j]*e)
                        if key[0]=='y':fac*=sign**e
                    else:fac*=sp.Symbol(key)**e
                if len(indices)==2:
                    i,j=indices
                    sy+=fac*r**(int(ex[1])+i+j)*(sp.ff(a,i)*sp.ff(b,j)+sp.ff(a,j)*sp.ff(b,i))
            assert sp.expand(sy)==0
    cub=4*w**3-45*w**2+132*w-71
    assert sp.Poly(cub,w).is_irreducible
    vec=[2*(w-5)*(w-4)*(w-3)*(w-2)*(2*w-13),
         3*(w-5)*(2*w-13)*(2*w-1),2*(w-3)*(2*w-1)]
    assert sp.expand(sum(v*vals[k][0] for v,k in zip(vec,rows)))==0
    assert sp.expand(sum(v*vals[k][1] for v,k in zip(vec,rows))+4*(w-5)*(w-3)*cub)==0
    kprof=sp.symbols('hF')*(sp.symbols('lGG')+sp.symbols('omG')**2)+sp.symbols('lFF')+4
    assert vec[0].subs(w,3)==0 and sp.expand(vec[1].subs(w,6)*vals['H30'][2]-132*kprof/r**2)==0
    print('pure-position cancellation and Euler syzygy verified')
    for k in rows:
        print(k,vals[k])
    s,q,M,eq=moments()
    assert sp.gcd(cub,2*w**2-14*w+23)==1
    assert eq.nth(2)==7*D**2/4
    assert sp.factor(eq.nth(24))==-9*C**2*(11*C-1)/2420
    assert all(eq.nth(20).subs({C:cc,B:1})!=0 for cc in [0,sp.Rational(1,11)])
    print('D=B=0, C=0 or 1/11')
    # Half-weight spin: coefficient of R y in W11, including the linear term.
    W,lin=vals['L4_W11'][:2]
    w9=sp.Rational(9,2)
    assert sp.expand(W.subs(w,w9)*(-3*C/4)+lin.subs(w,w9))==sp.Rational(3,2)-30*C
    assert sp.expand(W.subs(w,3)*(-3*C/2))==12*C and lin.subs(w,3)==0
    print('W11 half-weight and stationary-spin coefficients verified')
    print('complete')
if __name__=='__main__':
    verify()
