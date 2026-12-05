"""Test all angular and transported equations over the exact rank-deficient rate scheme."""
from ordinary_reduce import Plane
from ordinary_transport import calc
from qslib import singular as sg
import sys


def main(engine,char,c=2,d=3):
    char=int(char)
    spec,ans=calc(engine,(int(c),int(d)))
    pl=Plane(spec.K)
    r,h=pl.r,pl.h
    orig=(r+1)*(h+1)*(r*h-1)*(3*r*h-r-h-1)*(4*r*h+r+h)
    def coeff(k):
        g=pl.groups(ans[k].n)
        return tuple(g.get(i,pl.zero) for i in ((1,0,0),(0,1,0),(0,0,0)))
    a,b,c0=coeff("c_sum");d0,e,f=coeff("d_difference")
    polys=[pl.strip(p,orig) for p in (a*e-b*d0,b*f-c0*e,c0*d0-a*f)]
    def st(p):
        if char:
            p=p.context().from_dict({ex:(int(v.p)*pow(int(v.q),-1,char))%char for ex,v in p.terms()})
        return str(p)
    code=["LIB \"elim.lib\";",sg.ring(char,["r","h"],order="dp",name="rateRing"),
          "ideal I="+",".join(st(p) for p in polys)+";",
          "ideal K=std(sat(std(I),ideal("+st(orig)+")));",sg.emit("rate_length","vdim(K)"),
          sg.ring(char,["eta","chi","o","r","h"],order="(dp(3),dp(2))",name="profileRing"),
          "map inject=rateRing,r,h; ideal KP=std(inject(K));",
          "ideal P="+",".join(st(v.n) for v in ans.values())+";",
          "ideal EQ=reduce(P,KP); ideal G=std(KP+EQ);",sg.emit("pre_dimension","dim(G)"),
          "ideal B=std(sat(G,ideal(o-4)));",sg.emit("size","size(B)"),
          sg.emit("dimension","dim(B)"),sg.emit("length","vdim(B)"),
          'if(size(B)<=4 && vdim(B)>=0 && vdim(B)<=12){'+sg.emit("basis","B")+'}']
    res=sg.run("\n".join(code),timeout=700,max_rss_gb=2.45)
    if not res.ok:
        print("unfinished",res.reason,flush=True);return 3
    print("characteristic",char,"positions",c,d,res.values,flush=True)
    print("complete")
    return 0


if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
