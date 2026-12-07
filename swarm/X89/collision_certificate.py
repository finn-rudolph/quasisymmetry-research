"""Exact weighted initial forms and univariate guards for the quadratic chart."""
import sympy as sp
from collections import defaultdict

from collision_faces import forms


Y,g=sp.symbols("Y g")


def rational(c):
    return sp.Rational(int(c.p),int(c.q))


def first():
    r,f,minor=forms("first",(1,3,5))
    assert r.pivots==(0,3,6)
    matrix=r.inv[0].inv()/15
    assert matrix.det()==-90720
    print("normalized constant matrix",matrix,sep="\n")
    poly=[]
    for p,degree,factor,count in ((f,40,0,2),(minor[2],35,3,1)):
        a=0
        for m,c in p.terms():
            z,h=map(int,m[:2])
            assert 4*z+5*h==degree and (h-factor)%4==0
            j=(h-factor)//4
            assert 0<=j<=count and m[r.ring.names().index("k")]==sum(m[2:])==count-j
            a+=rational(c)*Y**j
        poly.append(sp.Poly(a,Y))
    P,Q=poly
    assert P.degree()==2 and Q.degree()==1 and P.TC()!=0
    ratio=P.eval(-Q.TC()/Q.LC())/P.TC()
    assert ratio!=0
    print("k != 0, (1,3,5): F/(k^2) and D12/(H^3 k) at z=1, Y=H^4/k")
    print(P.as_expr(),Q.as_expr(),sep="\n")
    print("P(root of Q)/P(0) =",ratio)


def second(pos):
    r,f,minors,b=forms("second",pos,(0,3,6,1,2,4,7),return_residual=True)
    assert r.pivots==(0,3,6)
    names=r.ring.names()
    gi=names.index("g")
    # A constant linear combination cancels every remaining profile other than g.
    ids=(2,4,7)
    nuisance=defaultdict(lambda:[0]*len(ids))
    for j,i in enumerate(ids):
        for m,c in minors[i].terms():
            if sum(m[2:])!=m[gi]:
                nuisance[tuple(m)][j]=rational(c)
    ker=sp.Matrix(list(nuisance.values())).nullspace()
    assert len(ker)==1
    weights=list(ker[0])
    den=sp.ilcm(*(w.q for w in weights))
    weights=[int(w*den) for w in weights]
    D=sum((minors[i]*w for i,w in zip(ids,weights)),r.zero)
    def as_edge(p,degree,shift):
        val=0
        for m,c in p.terms():
            z,h=map(int,m[:2])
            assert 2*z+3*h==degree and h>=shift and (h-shift)%2==0
            assert sum(m[2:])==m[gi]
            val+=rational(c)*Y**((h-shift)//2)*g**int(m[gi])
        return sp.Poly(val,Y,g).clear_denoms(convert=True)[1].primitive()[1].as_expr()
    P=as_edge(f,24,0)
    Q=as_edge(D,21,1)
    assert sp.degree(P,Y)==4 and sp.degree(Q,Y)==3
    assert sp.Poly(P,Y).LC().is_number and sp.Poly(Q,Y).LC().is_number
    guard0=sp.factor(P.subs(Y,0))
    resultant=sp.Poly(sp.resultant(P,Q,Y),g).primitive()[1].as_expr()
    print("k=0, position",pos,"integer multipliers of minors (12,14,17)",weights)
    print("P(0,g) =",guard0,"; resultant =",sp.factor(resultant))
    print("coefficients P, degrees Y=0..4",*[sp.expand(P).coeff(Y,j) for j in range(5)],sep="\n")
    print("coefficients Q, degrees Y=0..3",*[sp.expand(Q).coeff(Y,j) for j in range(4)],sep="\n")
    if pos==(1,3,5):
        assert Q.subs({Y:0,g:0})!=0 and resultant.subs(g,0)!=0
        coeffs={tuple(int(a) for a in m[2:]):c for m,c in b.terms() if m[0]==3 and m[1]==0 and not m[gi]}
        assert set(coeffs)=={(0,)*(len(names)-2)}
        leading=next(iter(coeffs.values()))
        assert leading
        print("g=k=0: z^3 coefficient in B1(z,0) =",leading,"; Q(0,0) =",Q.subs({Y:0,g:0}))
    return sp.Poly(resultant*guard0,g,domain=sp.QQ)


def main():
    first()
    a=second((1,3,5))
    b=second((1,2,3))
    common=a.gcd(b).monic().as_expr()
    print("gcd of the two full guards =",common)
    assert common==g**2


if __name__=="__main__":
    main()
