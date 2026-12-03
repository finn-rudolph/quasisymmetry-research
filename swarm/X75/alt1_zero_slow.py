"""Slow-spin faces, with the constants that each complete row already determines removed."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import sys
from math import comb
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X73"))
from curvature_pole import CurvaturePole,at_limits


def rows_and_limits(stage, harmonics=False):
    C=CurvaturePole(6)
    v=C.v;r=C.ring;ki=v["ki"]
    f=C.eval("L5_W12");g=(C.eval("L5_W21")*ki)%C.unit
    pol={"C":C.eval("C3")*ki**2,"W":C.eval("L4_W11")*ki,"P":(f+g)*ki,"N":f-g,
         "H":C.eval("L4_H03"),"Hb":C.eval("L4_H30")*ki**3,
         "J":C.eval("L5_H04"),"Jb":C.eval("L5_H40")*ki**4}
    if harmonics:
        for n in (3,4):
            terms=[(C.eval(f"L{n+1}_H{j}{n-j}")*ki**j)%C.unit for j in range(n+1)]
            for p in range(n+1):
                mat=[sum(comb(j,a)*comb(n-j,p-a)*(-1)**(p-a) for a in range(max(0,p-(n-j)),min(p,j)+1))
                     for j in range(n+1)]
                pol[f"H{n}_{p}"]=sum((c*t for c,t in zip(mat,terms)),r.constant(0))
    pol={name:(p%C.unit)%v["hF"]%v["hFF"] for name,p in pol.items()}
    if stage==-1:
        pol={name:p%v["hFFF"]%v["hFFFF"] for name,p in pol.items()}
    fixeds={}
    def fix_from_constant(name,var):
        groups=C.coefficients(pol[name])
        coeff=groups.get((0,0,0,0),r.constant(0))
        slope=coeff.derivative(list(v).index(var))
        assert slope.is_constant() and slope
        sol=v[var]-coeff/slope.leading_coefficient()
        fixeds[var]=sol
        rep=[sol if key==var else gen for key,gen in v.items()]
        for name,p in pol.items():
            if p.degrees()[list(v).index(var)]>0:
                pol[name]=p.compose(*rep)
    for ii,(row,var) in enumerate((("W","lFF"),("P","mFFF"),("H","hFFF"),("J","hFFFF"),("N","mFFG"))):
        if stage>ii:
            fix_from_constant(row,var)
    return C,{name:C.coefficients(p) for name,p in pol.items()},fixeds


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--stage",type=int,default=0)
    ap.add_argument("--rows",nargs="+",default=["C","W","P","N","H","J"])
    ap.add_argument("--pairs",nargs="+",required=True,help="r,q: x,l=O(k^-r), z~k^q")
    opts=ap.parse_args()
    C,rows,fixeds=rows_and_limits(opts.stage)
    print("fixed",fixeds,flush=True)
    X,L,Z=s.symbols("X L Z",nonzero=True)
    r,q=s.symbols("r q")
    for pair in opts.pairs:
        dr,dq=map(F,pair.split(","))
        print("r,q",pair,flush=True)
        for name in opts.rows:
            groups=rows[name]
            h=lambda e:e[0]-(e[1]+e[2])*dr+e[3]*dq
            top=max(map(h,groups))
            active={e:p for e,p in groups.items() if h(e)==top}
            val=at_limits(C,active,-r,q)
            print(name,top,val,flush=True)


if __name__=="__main__":
    main()
