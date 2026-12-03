"""Indicial equations after intrinsic substitution at a sqrt(k)-spin pole."""
from collections import defaultdict
import argparse
import sys
from pathlib import Path

import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X73"))
from curvature_pole import CurvaturePole


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("R",choices=("4/3","2"))
    args=parser.parse_args()
    R=s.Rational(args.R)
    C=CurvaturePole(5)
    X,U,V,r,Z=s.symbols("X U V r Z",nonzero=True)
    if R==s.Rational(4,3):Z=s.Integer(2)
    # k=1/t^2, x->X, l->RX, z=(Z+V t^r)/t; r noninteger
    val={str(k):s.Symbol(str(k)) for k in C.v}
    var={k:s.Integer(0) for k in C.v}
    val.update(k=1,ki=1,x=X,l=R*X,z=Z,hF=X*X)
    val["hFF"]=X**2*(6+3*R/2-val["omF"]-2*X*val["omG"]-(6*R-3)*Z**2/4)
    var.update(l=U,z=V)
    for j in range(6):
        val[f"r{j}"]=0
        val[f"t{j}"]=s.Rational(1,2) if j==0 else 0
        var[f"r{j}"]=(-r/2)**(j+1)*U/(R*X)
        var[f"t{j}"]=(-r/2)**(j+1)*V/Z
    W12,W21=C.eval("L5_W12"),C.eval("L5_W21")*C.v["ki"]
    rows={"C3":C.eval("C3"),"W11":C.eval("L4_W11"),"P":W12+W21,"N":W12-W21}
    matrix=[]
    for name,f in rows.items():
        f=f%C.unit
        terms=list(f.terms())
        top=max(2*(e[0]-e[1])+e[4] for e,_ in terms)
        ls=defaultdict(lambda:0)
        for ex,c in terms:
            if 2*(ex[0]-ex[1])+ex[4]!=top:continue
            for j,(v,a) in enumerate(zip(C.v,ex)):
                if not a or not var[v]:continue
                mon=s.Rational(int(c.p),int(c.q))*a
                for i,(w,b) in enumerate(zip(C.v,ex)):
                    if b-int(i==j):mon*=val[w]**(b-int(i==j))
                ls[v]+=mon
        out=s.expand(sum(s.factor(c)*var[v] for v,c in ls.items()))
        print(name,top,"U",s.factor(out.diff(U)),"V",s.factor(out.diff(V)),flush=True)
        matrix.append([s.factor(out.diff(w).subs(X,1)) for w in (U,V)])
    minors=[]
    for i in range(len(matrix)):
        for j in range(i):
            minors.append(s.factor(matrix[j][0]*matrix[i][1]-matrix[j][1]*matrix[i][0]))
    if R==s.Rational(4,3):
        print("minor gcd:",s.factor(s.gcd_list(minors)),flush=True)
        assert s.factor(matrix[2][0]+s.Rational(21,4)*matrix[1][0])==0
        assert s.factor(matrix[2][1]+s.Rational(21,4)*matrix[1][1]-8*(r-1)/9)==0
    else:
        # Z,r nonzero. Every noninteger exponent also has r != 2,3.
        inv=s.Symbol("inv")
        G=s.groebner(minors+[inv*Z*r*(r-2)*(r-3)-1],inv,Z,r)
        print("elimination:",[s.factor(f) for f in G.polys[-2:] for f in [f.as_expr()]],flush=True)
        N=(2*r-3)*(5*r-3)*(4*r**2-8*r+7)*(6*r**2-10*r+3)
        assert G.reduce(N)[1]==0
        for rate,required in [(s.Rational(3,2),1),(s.Rational(3,5),4)]:
            check=s.groebner([f.as_expr().subs(r,rate) for f in G.polys],inv,Z)
            assert check.reduce(Z**2-required)[1]==0
    print("EXIT 0")


if __name__=="__main__":main()
