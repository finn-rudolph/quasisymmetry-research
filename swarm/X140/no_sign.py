"""Three additional coefficient checks for the mixed equations without (29).

Section p=1 starts with the unreduced scalar equations of surface_audit,
which eliminate y' exactly using the energy.
"""
import sys
import sympy as s
from surface_audit import w,m,y,x,x1,x2,x3,alpha,b,c,d,g,h0,k0,check,expressions

def J_one():
    J,L=s.symbols("J L")
    V=1-2*(J+s.Rational(1,4))*L
    T=(-4+4*L-(128*J**2+1)*L**2)/(4*J*(16*J+1))
    P=s.cancel(4*J*(J+1)*T+(4*(2*J+1)*L-2)*V)
    Q=s.cancel(V*P.diff(J)+T*P.diff(L))
    f,h=[s.factor(t.subs(J,1)) for t in (P,Q)]
    print('P at J=1',f)
    print('transport at J=1',h)
    print('resultant in L',s.resultant(f,h,L))
    assert s.gcd(f,h)==1

def lower():
    C=s.Symbol("C")
    X=2*b*m
    r=X**2+C**2
    L=-2*alpha*r.diff(m)
    B1=3*L/8+alpha*r.diff(m)+2*C**2*X+b*(2*m*r+2*m*alpha*X.diff(m)+3*alpha*X)
    check('bounded torsion',s.expand(-2*X*B1).coeff(m,4)+32*b**4)

def endpoint():
    C,J,X,K,Z,X1,X2,X3=s.symbols("C J X K Z X1 X2 X3")
    V=3*C/2
    A1=-C*X+b*m/(8*C)
    B1=4*C**4*X-2*b*m*C**2
    B0=4*C**4*Z+16*C**3*X*J-4*b*m*C*J+g*m**3/2
    A0=-C*Z-J*X-b*m*J/(8*C**2)-X/(16*C)-C*X2
    N0=h0-6*b*m*m-48*C**2*J-3*C
    _,_,a,B,dn,Ga=expressions()
    def coeff(f):
        # w^0 term after x=X/w+Z/w^2, y=Cw+J+K/w,
        # x^(i)=Xi/w+O(1/w^2), i>0. No terms of higher degree than two.
        out=s.S.Zero
        for t in s.Add.make_args(s.expand(f)):
            p=t.as_powers_dict()
            i=int(p.get(y,0))
            j=int(p.get(x,0))
            n=int(p.get(w,0)+i-sum(p.get(v,0) for v in (x,x1,x2,x3)))
            if n<0: continue
            assert n<=2
            assert n==0 or not (p.get(x1,0)+p.get(x2,0)+p.get(x3,0))
            z=t.xreplace({w:s.S.One,y:C,x:X,x1:X1,x2:X2,x3:X3,alpha:-C/2})
            out+=z*[1,i*J/C+j*Z/X,
                    i*K/C+s.binomial(i,2)*J**2/C**2+i*j*J*Z/(C*X)+s.binomial(j,2)*Z**2/X**2][n]
        return s.expand(out)
    check('p=1 n constant',coeff(dn)-N0)
    check('p=1 right side of a prime',coeff(Ga)+b*(J**2+C*K)/2)
    print('p=1 constant a',s.collect(coeff(a),[Z,X,J]))
    print('p=1 constant B minus high terms',s.collect(s.expand(coeff(B)-B0),[X,J]))
    check('p=1 constant a',coeff(a)-A0)
    check('p=1 constant B',coeff(B)-B0-2*C**2*X+2*C*A1+5*b*m/8+3*c*m-3*d*m**2/2+k0)
    high={J:-3*b*m**2/(2*C**2),X:5*b*m/(2*C**2),g:3*b**2/(2*C)}
    K4=-(high[J]**2)/C
    E=4*C**2*Z+4*C*X*J+4*C*J*high[J].diff(m)+V*(2*J*high[J].diff(m)+2*C*K4.diff(m))
    high[Z]=21*b**2*m**3/(8*C**5)
    check('p=1 energy forces leading Z',E.subs(high))
    check('p=1 B0 cubic',B0.subs(high)+171*b**2*m**3/(4*C))
    eq=V*B0.subs(high).diff(m)+(2*X*B1).subs(high)+2*J*B1.subs(high).diff(m)+3*b*N0/4
    check('p=1 companion obstruction',s.expand(eq.subs(high)).coeff(m,2)+1015*b**2/8)

def main():
    J_one()
    lower()
    endpoint()
    print('PASS all additional coefficient checks.')

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
