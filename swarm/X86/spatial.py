"""Highest degree under (c,d,A,T) -> (s c,s d,A/s,T/s^2) at finite F and K0=0."""
import sys
from pathlib import Path
from collections import defaultdict
from functools import lru_cache

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X84"))
from stationary_chart import table, TOP, Chart
from tie_balance import Ring, Q
import sympy as sp


@lru_cache(None)
def graded_table(engine,key):
    target=2-TOP[key][1]
    groups=defaultdict(lambda:sp.S.Zero)
    for h,l,a,factors,cf in table(engine,key):
        jets=tuple((n,p) for n,p in factors if n[0] in "cdsy" and (not n[1:] or n[1:].isdigit()))
        deg=sum((1-int(n[1:] or "0"))*p for n,p in jets)-a-2*h
        if deg<target:continue
        pr=sp.Rational(int(cf.p),int(cf.q))*sp.prod(sp.Symbol(n)**p for n,p in factors if (n,p) not in jets)
        groups[deg,h,l,a,jets]+=pr
    out=[]
    o,og,l,mg,eta,chi,b,lf,hf=sp.symbols("omF omG lGG mGGG eta chi b lFF hF")
    for (deg,h,lpot,a,jets),pf in groups.items():
        pf=sp.expand(pf.subs(sp.Symbol("lFG"),-o*og/2))
        if not pf:continue
        assert deg==target,(key,h,lpot,a,jets,pf,deg,target)
        simple=sp.expand(pf.subs({og:0,l:0,mg:chi,b:1,lf:eta},simultaneous=True))
        # Some profile combinations arise only after use of the solving rows;
        # keep such terms separate if they do not combine in this raw monomial.
        if sp.expand(simple.subs({eta:lf+hf*(og**2+l),chi:b*(og**3+3*og*l+mg)})-pf):
            simple=pf
        out.append((h,lpot,a,jets,simple))
    return out


class Graded(Chart):
    def __init__(self,engine,order):
        self.engine=engine
        names=["c","ic","d","id","U","V","L","n","z","A","T","omF","eta","chi","b","hF","omG","lFF","lGG","mGGG"]
        self.r=r=Ring(names,["c","d"],["n","z","A","T"],order)
        g=r.g;c,d,U,V,L,n,z,A,T=(g[k] for k in ("c","d","U","V","L","n","z","A","T"))
        self.F=F=L*(U+V)-16*U*V+n
        self.profile={}
        self.field={}
        self.put("c",U);self.put("d",V);self.put("U",z);self.put("V",r.zero);self.put("z",r.zero)
        self.put("L",2*L*(A-T*L*(c+d)));self.put("A",-A**2);self.put("T",2*T*(T*L*(c+d)-A))
        dF=-2*T*L*(c+d)*F
        def put_n():
            self.put("n",dF-self.field["L"]*(U+V)-L*(z+self.field["V"])+16*(z*V+U*self.field["V"]))
        put_n()
        self.put("V",-self.row("C3")*g["ic"]/8);put_n()
        self.put("z",-self.row("W11")*g["id"]/32)
        assert not self.row("C3") and not self.row("W11")
        self.jets=self.make_jets()

    def row(self,key):
        r=self.r; g=r.g
        jets=getattr(self,"jets",None) or self.make_jets()
        out=r.zero
        for h,l,a,fac,pf in graded_table(self.engine,key):
            if h<0:
                assert key=="C3"
                out+=self.F
                continue
            if h+a>r.order:continue
            term=g["T"]**h*g["L"]**l*g["A"]**a
            coeff=r.zero
            pp=sp.Poly(pf,*sorted(pf.free_symbols,key=str)) if pf.free_symbols else None
            for ex,v in (pp.terms() if pp is not None else [((),pf)]):
                f=r.K.constant(Q(int(v.p),int(v.q)))
                if ex:
                    for n,i in zip(pp.gens,ex):f*=g[str(n)]**i
                coeff+=f
            term*=coeff
            for n,p in fac:
                for _ in range(p):term=r.red(term*jets[n])
            out+=term
        return r.red(out)


if __name__=="__main__":
    for key in ("C3","W11","H30","W30","W31","H41","H42"):
        t=graded_table(sys.argv[1],key)
        print(key,"terms",len(t),"profile factors",sorted(set(str(p) for *_,p in t if p.free_symbols)),flush=True)
    print("complete")
