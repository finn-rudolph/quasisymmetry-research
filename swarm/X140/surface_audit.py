"""Check the differential estimates (35)-(37) for every rational weight.

No numerical samples. For each Laurent monomial the inequalities are affine
on cells of a triangle in (p,j), cut by the three choices for beta.
"""
import sys
from fractions import Fraction as Q
from itertools import combinations
import sympy as s

w,m,y=s.symbols('w m y')
x,x1,x2,x3=s.symbols('x x1 x2 x3')
K0,K1,K2=s.symbols('K0 K1 K2')
alpha,b,c,d,g,h0,k0=s.symbols('alpha b c d g h0 k0')
u=1/w
r=x*x+y*y
E=r+w/4
dy=(b*m*w-2*x*x1-w*x/2)/(2*y)
variables=(w,m,y,x,x1,x2)
vel=(2*w*x,alpha+2*y/w,dy,x1,x2,x3)
def D(f):
    assert not f.has(x3)
    return s.expand(sum(s.diff(f,t)*v for t,v in zip(variables,vel)))

def check(label,q):
    if s.cancel(q) != 0:
        raise ArithmeticError((label,s.cancel(q)))
    print('PASS',label,flush=True)

def expressions():
    S=x*dy-y*x1+(E+r)*y
    H=2*E**2+w*w/16-(x1-2*y*y)**2-(dy+2*x*y)**2
    a=s.expand(D(S)-3*b*(w*m*y-x))
    check('energy',D(E)-b*m*w)
    check('(35)',a+y*(x2+2*x*x1+w*x)-x*D(dy)-(2*x**2+w/4)*dy-3*b*x)
    P=k0+3*c*m-3*d*m*m/2-g*m**3/2
    B=s.expand(u*(D(u*H)-2*u*y*a)-P+(d+g*m)*u*u/2
               +b*(-13*m/8+2*m*u*r+2*u*m*x1+2*u*u*dy+3*alpha*u*x))
    dn=h0-6*b*m*m-u*u*(4*S+8*E*y+2*b)
    R=s.expand(D(B)+3*b*dn/4)
    K=s.expand(x1-4*x*x-w*w*R/(4*y**4))
    Ga=s.expand(w*(c-d*m-g*(m*m+u*u)/2)-b*(r/2+alpha*w*y))
    reduced=s.expand(((Ga-D(a))/y).subs({
        x1:4*x**2+K0, x2:32*x**3+8*x*K0+K1,
        x3:384*x**4+128*x*x*K0+8*K0**2+8*x*K1+K2}))
    error=s.expand(reduced-480*x**4-6*w*x**2+b*(y/2+alpha*w))
    return K,error,a,B,dn,Ga

def weights(q):
    records=set()
    for t in s.Add.make_args(s.expand(q)):
        e=t.as_powers_dict()
        assert all(t0.is_Integer for t0 in e.values())
        assert all(v in (w,y) or n>=0 for v,n in e.items())
        power=lambda v:int(e.get(v,0))
        n=power(K0)+power(K1)+power(K2)
        a=power(y)+power(m)
        b0=power(w)-power(m)
        c0=(power(x)+2*power(x1)+3*power(x2)+4*power(x3)
            +power(K1)+2*power(K2)-power(m))
        records.add((a,b0,c0,n))
    return sorted(records)

def sample_vertices():
    # Affine form a+b*p+c*j. Both beta and T are affine on the cells cut
    # out by these lines. Use the entire line arrangement including p=0.
    domain=[(0,1,0),(0,0,1),(1,-1,-1)] # p,j,1-p-j nonnegative
    beta=[(-1,0,0),(-2,0,4),(-2,1,2)]
    lines=domain+[tuple(x-y for x,y in zip(A,B)) for A,B in combinations(beta,2)]
    out=set()
    for (a1,b1,c1),(a2,b2,c2) in combinations(lines,2):
        det=b1*c2-b2*c1
        if not det: continue
        p,j=Q(c1*a2-c2*a1,det),Q(b2*a1-b1*a2,det)
        if min(p,j,1-p-j)<0: continue
        beta0=max(a+b0*p+c0*j for a,b0,c0 in beta)
        out.add((p,j,beta0))
    return sorted(out)

def verify_weights(K,error):
    v=sample_vertices()
    print('vertices p,j,beta', [(str(p),str(j),str(k)) for p,j,k in v])
    for label,f,strict in [('(36)',K,False),('(37)',error,True)]:
        wts=weights(f)
        for a,b0,c0,n in wts:
            for p,j,beta in v:
                gap=beta+2*strict-(a+b0*p+c0*j+n*beta)
                if gap<0 or (strict and gap==0 and p>0):
                    raise ArithmeticError((label,(a,b0,c0,n),p,j,beta,gap))
        print('PASS',label,len(s.Add.make_args(f)),'terms,',len(wts),
              'different weights, strict' if strict else 'different weights',flush=True)

def endpoint(a,B,dn,Ga):
    C,J,X,X1,X2,X3=s.symbols('C J X X1 X2 X3')
    # w -> infinity, x^{(i)}=O(1/w), y=Cw+J+o(1), C=-2alpha.
    # Take the coefficient of w by exact leading-power comparison.
    for label,f,target in [
        ('a',a,-C*X+b*m/(8*C)),('B',B,4*C**4*X-2*b*m*C**2),
        ('dn',dn,-16*C**3),('a RHS',Ga,c-d*m-g*m**2/2-b*C*J/2)]:
        # Expand (C+J/w)^k only down to the needed order for each monomial.
        q=s.S.Zero
        for term in s.Add.make_args(s.expand(f)):
            e=term.as_powers_dict()
            k=int(e.get(y,0))
            n=int(k+e.get(w,0)-sum(e.get(z,0) for z in (x,x1,x2,x3)))
            if n<1: continue
            coef=term.xreplace({w:s.S.One,y:s.S.One,x:X,x1:X1,x2:X2,x3:X3,alpha:-C/2})
            q+=coef*sum(s.binomial(k,j)*C**(k-j)*J**j*w**(n-j) for j in range(n))
        check('p=1 '+label,q-w*target)
    V=alpha+2*C
    Xp=(2*b*V*C*C+12*b*C**3)/(4*C**4*V)
    Jpp=(-2*C*Xp+b/(2*C))/V
    check('p=1 J second derivative',(Jpp+3*b/(4*alpha**2)).subs(C,-2*alpha))

def main():
    K,error,a,B,dn,Ga=expressions()
    verify_weights(K,error)
    endpoint(a,B,dn,Ga)
    print('PASS all estimates and endpoint identities.')

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
