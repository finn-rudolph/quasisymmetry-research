"""Eliminate scalar profiles in the ordinary chart before exact rate-plane saturation."""
from ordinary_transport import calc
from affine_graph import Rat
from flint import fmpq_mpoly_ctx
from hashlib import sha256
from functools import lru_cache
from itertools import combinations
from qslib import singular as sg
import sys


class Plane:
    def __init__(self,K):
        self.K=K
        self.B=fmpq_mpoly_ctx.get(("r","h"))
        self.r,self.h=self.B.gens();self.one=self.B.constant(1);self.zero=self.B.constant(0)
        ns=K.names()
        self.rates=[ns.index(i) for i in ("r","h")]
        self.profiles=[ns.index(i) for i in ("o","chi","eta")]
    def groups(self,p):
        g={}
        for e,v in p.terms():
            i=tuple(int(e[j]) for j in self.profiles)
            g.setdefault(i,{})[tuple(e[j] for j in self.rates)]=v
        return {i:self.B.from_dict(y) for i,y in g.items()}
    def insert(self,g,params):
        if not g:return self.zero
        ds=[max(j[i] for j in g) for i in range(3)]
        @lru_cache(None)
        def term(i,e):
            n,d=params[i]
            return n**e*d**(ds[i]-e)
        return sum((co*term(0,a)*term(1,b)*term(2,c) for (a,b,c),co in g.items()),self.zero)
    def describe(self,p):
        return (tuple(map(int,p.degrees())),len(p),sha256(str(p).encode()).hexdigest()[:16])
    def strip(self,p,guard):
        while p:
            common=p.gcd(guard)
            if common.is_constant():break
            p=p//common
        return p/p.leading_coefficient() if p else p


def exact_ideal(plane,polys,guard,char,timeout=600):
    # Saturate the two-variable ideal before introducing any inverse variables.
    # The unabridged input is reconstructed over Q by the same generator.
    names=list(plane.B.names())
    def st(p):
        if char:
            p=plane.B.from_dict({e:(int(v.p)*pow(int(v.q),-1,char))%char for e,v in p.terms()})
        return str(p)
    code=['LIB "elim.lib";',sg.ring(char,names,order="dp",name="rateRing"),
          "ideal I="+",".join(st(p) for p in polys)+";","ideal G=std(I);",
          sg.emit("unsaturated_dimension","dim(G)"),
          "ideal B=sat(G,ideal("+st(guard)+"));","B=std(B);",
          sg.emit("size","size(B)"),sg.emit("dimension","dim(B)"),sg.emit("degree","vdim(B)"),
          'if(size(B)<=4 && vdim(B)>=0 && vdim(B)<=12){'+sg.emit("basis","B")+'}']
    ret=sg.run("\n".join(code),timeout=timeout,max_rss_gb=2.5)
    if not ret.ok:
        print("unfinished exact-plane operation",ret.reason,flush=True);return False
    assert int(ret.values["dimension"])<=int(ret.values["unsaturated_dimension"])
    print("characteristic",char,ret.values,flush=True)
    return True


def resultant_bounds(plane,forms):
    p=forms["DH"]
    bounds=[]
    for variable,keep in (("h","r"),("r","h")):
        g=None
        for k in ("T_DH","T_c_sum","T_d_difference"):
            a=p.resultant(forms[k],variable)
            assert a
            g=a if g is None else g.gcd(a)
            print("eliminate",variable,k,"current degree",g.degrees(),flush=True)
        sq=g//g.gcd(g.derivative(keep))
        sq=sq/sq.leading_coefficient()
        print("squarefree",keep,plane.describe(sq),"factor degrees",
              [(tuple(map(int,f.degrees())),e) for f,e in sq.factor()[1]],flush=True)
        bounds.append(sq)
    return bounds


def main(engine,c,d,which="summary",char="0"):
    p,ans=calc(engine,(int(c),int(d)),angular_only=which in ("minor","eta"))
    plane=Plane(p.K);one,zero=plane.one,plane.zero
    r,h=plane.r,plane.h
    orig=(r+1)*(h+1)*(r*h-1)*(3*r*h-r-h-1)*(4*r*h+r+h)
    groups={k:plane.groups(v.n) for k,v in ans.items()}
    for name in groups:print(name,"profile degrees",sorted(groups[name]),"terms",len(ans[name].n),flush=True)
    def lin(g):
        assert set(g)<={(1,0,0),(0,1,0),(0,0,0)}
        return [g.get(i,zero) for i in ((1,0,0),(0,1,0),(0,0,0))]
    a,b,c0=lin(groups["c_sum"]);d0,e,f=lin(groups["d_difference"])
    initial=a*e-d0*b;no=b*f-e*c0;nc=d0*c0-a*f
    assert initial
    phi=plane.strip(initial,orig)
    print("profile rank factor",plane.describe(phi),str(phi) if len(phi)<45 else "",flush=True)
    if which=="minor":
        g=[plane.strip(phi,orig),plane.strip(no,orig),plane.strip(nc,orig)]
        if not exact_ideal(plane,g,orig,int(char)):return 3
        print("complete");return 0
    op,cp=Rat(no,initial),Rat(nc,initial)
    params=[(op.n,op.d),(cp.n,cp.d),(one,one)]
    H=groups["H"]
    coefH=H.get((0,0,1),zero)
    assert coefH and all(k==0 or (i,j,k)==(0,0,1) for i,j,k in H)
    # Use the radial linear coefficient with exactly the same clearing power
    # of the common omega and chi denominators as the constant coefficient.
    H0={i:z for i,z in H.items() if i[2]==0}
    dx=max(i[0] for i in H0);dy=max(i[1] for i in H0)
    ep=Rat(-plane.insert(H0,params),coefH*op.d**dx*cp.d**dy)
    params[2]=ep.n,ep.d
    guard=orig*initial*coefH*(op.n-4*op.d)
    for name,v in (("omega",op),("chi",cp),("eta",ep)):
        print(name,"numerator and denominator",plane.describe(v.n),plane.describe(v.d),flush=True)
    print("additional eta-pivot factors",plane.strip(coefH,orig).factor(),flush=True)
    if which=="eta":
        gp=plane.strip(coefH,orig*initial)
        const=plane.strip(plane.insert(H0,params),orig*initial)
        dh=groups["DH"]
        A={ (i,j,0):v for (i,j,k),v in dh.items() if k==1}
        print("additional DH-pivot factors",plane.describe(plane.insert(A,params)),flush=True)
        if not exact_ideal(plane,[gp,const],orig*initial*(op.n-4*op.d),int(char)):return 3
        print("complete");return 0
    forms={}
    for name,g in groups.items():
        v=plane.strip(plane.insert(g,params),guard)
        if v:
            forms[name]=v
            print(name,"projected polynomial",plane.describe(v),flush=True)
    assert not any(k in forms for k in ("H","c_sum","d_difference"))
    if which in ("field","witness"):
        from nf_poly import generic_field
        if not generic_field(plane,forms,guard,"minor_rur_r.txt" if which=="witness" else None):
            print("remaining admissible field factor")
            return 3
    elif which=="symmetric":
        from symmetric_plane import Symmetric
        si=Symmetric()
        eq,g=si.system(forms,guard)
        print("sum/product degrees",[f.degrees() for f in eq],flush=True)
        if not exact_ideal(si,eq,g,int(char)):return 3
    elif which=="resultants":
        bounds=resultant_bounds(plane,forms)
        g=guard
        for b in bounds:g=g%b
        test=[]
        for f in forms.values():
            for b in bounds:f=f%b
            if f:test.append(f)
        if not exact_ideal(plane,[*bounds,*test],g,int(char)):return 3
    elif which=="test":
        if not exact_ideal(plane,list(forms.values()),guard,int(char)):return 3
    print("complete",flush=True)
    return 0


if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
