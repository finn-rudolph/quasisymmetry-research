"""Taylor graphs over Q for the physical finite-forcing half-wall.

U,V remain coefficient variables while taking all derivatives. Specializations
of rates, positions and profiles are applied only to the finished row tables.
The two implicit variables may include A when a velocity normal is a better clock.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X84"))
from affine_vanish import Free
from critical_jets import Rat
from tie_balance import PROFILE, Q
from flint import fmpq_mpoly_ctx
import sympy as sp


@lru_cache(None)
def raw(engine, degree, keys):
    if engine.startswith("graded_"):
        from spatial import Graded
        ch=Graded(engine[len("graded_"):],degree)
    else:
        ch=Free(engine,degree)
    r=ch.r
    # kappa := K0/(4-o) is introduced during scalar evaluation. Keep it out of
    # the field by storing the coefficient of kappa in a separate free profile
    # slot unused by the lower equations. Instead, construct H derivatives from
    # the separate smooth product and insert kappa after applying the field.
    def base(key):
        if key=="K30":
            return r.red(-Q(4,3)*r.g["L"]*r.g["A"]*ch.F)
        if key=="K40":
            return r.red(r.g["L"]**2*r.g["A"]**2*ch.F)
        return ch.row(key)
    @lru_cache(None)
    def get(key):
        if key.startswith("D"):
            return ch.E(get(key[1:]))
        if key=="J":
            return r.red(3*get("DH30")+get("W31"))
        if key=="I":
            return r.red(get("DW30")-2*get("H41"))
        if key=="B":
            return r.red(get("DW31")-4*get("H42"))
        return base(key)
    return ch,{k:get(k) for k in keys}


class Scalars:
    def __init__(self, substitutions):
        symbols=sp.symbols("c d r h o kap rho eta chi beta hF hFF hFFF hFFFF omG lFF lGG mFFF mFFG mFGG mGGG")
        self.sym={str(s):s for s in symbols}
        supplied={sp.Symbol(k):sp.sympify(v, locals=self.sym) for k,v in substitutions.items()}
        for _ in range(len(supplied)):
            new={k:v.xreplace({s:x for s,x in supplied.items() if s!=k}) for k,v in supplied.items()}
            if new==supplied:break
            supplied=new
        self.sym.update({str(k):v for k,v in supplied.items()})
        r,h,o,kap=(self.sym[k] for k in ("r","h","o","kap"))
        self.values={**self.sym,"U":(1+r)/16,"V":(1+h)/16,"omF":o,"b":self.sym["beta"],
                     "L":1,"ic":1/self.sym["c"],"id":1/self.sym["d"],
                     "lFG":((4-o)*kap-o*self.sym["omG"])/2}
        # Sympify integer specializations before arithmetic in subsequent code.
        self.values={k:sp.cancel(v) for k,v in self.values.items()}
        self.syms=sorted(set().union(*(v.free_symbols for v in self.values.values())),key=str)
        if not self.syms:self.syms=[sp.Symbol("unused")]
        self.K=fmpq_mpoly_ctx.get(tuple(map(str,self.syms)))
        self.one=self.K.constant(1)
        self.Z=Rat(self.K.constant(0),self.one)
        self.O=Rat(self.one,self.one)
        self.val={k:self.from_expr(v) for k,v in self.values.items()}

    def from_expr(self,expr):
        def poly(p):
            return self.K.from_dict({e:Q(int(c.p),int(c.q)) for e,c in sp.Poly(p,*self.syms,domain="QQ").terms()})
        n,d=sp.cancel(expr).as_numer_denom()
        assert d!=0
        return Rat(poly(n),poly(d))

    @lru_cache(None)
    def power(self,k,e,den=False):
        return (self.val[k].d if den else self.val[k].n)**e

    def scalar(self,terms,names):
        if not terms:return self.Z
        data=[(tuple((k,int(j)) for k,j in zip(names,e) if j),coeff) for e,coeff in terms.items()]
        powers={}
        for ex,_ in data:
            for key,j in ex:
                if not self.val[key].d.is_one():powers[key]=max(powers.get(key,0),j)
        den=self.one
        for k,m in powers.items():den*=self.power(k,m,True)
        num=self.K.constant(0)
        for ex,coeff in data:
            v=self.K.constant(coeff)
            for k,j in ex:
                v*=self.power(k,j)
                if not v:break
            if v and powers:
                ee=dict(ex)
                for k,m in powers.items():v*=self.power(k,m-ee.get(k,0),True)
            num+=v
        return Rat(num,den)


def required(keys):
    more=set(keys)
    for k in keys:
        if k.endswith("H30"):more.add(k[:-3]+"K30")
        if k.endswith("H40"):more.add(k[:-3]+"K40")
        if k=="J":more.add("DK30")
    return tuple(sorted(more))


def tables(engine,order,sc,keys):
    need=required(keys)
    divkeys={k for k in keys if k.lstrip("D") in ("J","I","B")}
    # Raw E with frozen speed. Actual and frozen derivatives of a normalized
    # un-divided constraint differ by a multiple of that constraint at L=1.
    ch, fs=raw(engine,order+int(bool(divkeys & set(keys))),need)
    names=ch.r.names
    small=("n","z","A","T")
    inds=[names.index(k) for k in small]
    keep=[i for i,k in enumerate(names) if k not in small]
    kept=[names[i] for i in keep]
    O,Z=sc.O,sc.Z
    F=sc.val["U"]+sc.val["V"]-sc.from_expr(16)*sc.val["U"]*sc.val["V"]
    assert F.n,"F0 must be a unit on this chart"
    tau=(sc.from_expr(4)-sc.val["omF"])/F
    collected={}
    for k,poly in fs.items():
        groups=defaultdict(dict)
        lim=order+int(k in divkeys or k=="DK30" and "J" in keys)
        for e,coeff in poly.terms():
            i,j,a,t=[int(e[u]) for u in inds]
            if i+j+a+2*t>lim:continue
            groups[i,j,a,t][tuple(e[u] for u in keep)]=coeff
        tab={}
        for (i,j,a,t),terms in groups.items():
            p=sc.scalar(terms,kept)
            if not p.n:continue
            if t:p=p*(tau**t)
            for extra in range((lim-i-j-a-2*t if t else 0)+1):
                v=p if not extra else p*sc.from_expr((-1)**extra*comb(t+extra-1,extra))/(F**extra)
                mon=(i+extra,j,a+2*t)
                tab[mon]=tab.get(mon,Z)+v
        collected[k]=tab
    out={}
    for k in keys:
        tab=dict(collected[k])
        adds=[]
        if k.endswith("H30"):adds=[(k[:-3]+"K30",sc.val["kap"])]
        if k.endswith("H40"):adds=[(k[:-3]+"K40",sc.val["rho"])]
        if k=="J":adds=[("DK30",sc.from_expr(3)*sc.val["kap"])]
        for name,factor in adds:
            if factor.n:
                for mon,v in collected[name].items():tab[mon]=tab.get(mon,Z)+v*factor
        if k in divkeys:
            assert all(a or not p.n for (i,j,a),p in tab.items()),k
            tab={(i,j,a-1):p for (i,j,a),p in tab.items() if a and p.n}
        out[k]={mon:p for mon,p in tab.items() if p.n and sum(mon)<=order}
    return out


def graph(tabs,sc,order,pivots,clock=2):
    """Solve two rows in the other two variables, with q^1 coefficient of clock = 1."""
    O,Z=sc.O,sc.Z
    i,j=[v for v in range(3) if v!=clock]
    units=[tuple(int(a==b) for b in range(3)) for a in range(3)]
    M={k:[tab.get(mon,Z) for mon in units] for k,tab in tabs.items()}
    w,b=pivots
    det=M[w][i]*M[b][j]-M[w][j]*M[b][i]
    assert det.n,("vanishing pivot",pivots)
    series=[[Z]*(order+1) for _ in range(3)]
    series[clock][1]=O
    out={}
    for weight in range(1,order+1):
        @lru_cache(None)
        def moncoef(ex,h):
            if sum(ex)>h:return Z
            if not any(ex):return O if h==0 else Z
            p=next(k for k in range(3) if ex[k])
            lower=tuple(v-int(k==p) for k,v in enumerate(ex))
            return sum((series[p][l]*moncoef(lower,h-l) for l in range(1,h+1) if series[p][l].n),Z)
        vals={k:sum((p*moncoef(ex,weight) for ex,p in t.items() if sum(ex)<=weight),Z) for k,t in tabs.items()}
        di=(M[w][j]*vals[b]-M[b][j]*vals[w])/det
        dj=(M[b][i]*vals[w]-M[w][i]*vals[b])/det
        series[i][weight]=di
        series[j][weight]=dj
        out[weight]={k:v+M[k][i]*di+M[k][j]*dj for k,v in vals.items()}
        assert not out[weight][w].n and not out[weight][b].n
    return det,series,out


def sym(v):
    def expr(p):
        return sp.sympify(str(p).replace("^","**"),locals={k:sp.Symbol(k) for k in p.context().names()})
    return sp.factor(expr(v.n)/expr(v.d))
