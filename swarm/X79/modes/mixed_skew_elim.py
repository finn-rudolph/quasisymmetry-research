"""Successive low-degree eliminants for the generic skew round Jordan chart."""

from itertools import combinations
from mixed_reduced import skew_generic
import argparse

pa=argparse.ArgumentParser()
pa.add_argument("--p",type=int,default=40009)
pa.add_argument("--n",type=int,default=6)
pa.add_argument("--first",type=int,default=6)
pa.add_argument("--second",type=int,default=2)
pa.add_argument("--factor",action="store_true")
pa.add_argument("--boundary",action="store_true")
pa.add_argument("--shuffle",action="store_true")
pa.add_argument("--anchors",help="only these B[0] vs B[j] projections, comma separated")
pa.add_argument("--write-exact",help="write the first univariate Q projection as primitive integer coefficients")
pa.add_argument("--certificate",action="store_true",help="retain only exact Q factors with all modular projections")
op=pa.parse_args()
rows=skew_generic(op.n,op.p)
F=[f for _,_,_,f in rows]
rr,t,g,l=F[0].context().gens()
fac=[g,2*g-2*l+3,2*g+2*l-1,2*g+2*l+1]
def strip(f,units):
    if f:
        for u in units:
            while not f%u:f=f//u
    return f
if op.boundary:
    from mixed_reduced import universal
    _,initial,_=universal("skew",4,op.p)
    cc=initial[0][-1]
    v=cc.derivative("rr")*rr-cc
    ctx=F[0].context()
    line=-g-ctx.constant(1)/2
    local=v.compose(rr,t,g,line)
    units=[g,t]+[q for q,e in local.factor()[1]]
    Fs=[strip(f.compose(rr,t,g,line),units) for f in F]
    print("boundary units",[str(q) for q in units],flush=True)
    G=None
    for i,j in combinations(range(len(Fs)),2):
        res=strip(Fs[i].resultant(Fs[j],"t"),[g])
        if not res:continue
        G=res if G is None else G.gcd(res)
        print("boundary gcd",i,j,G.factor() if G.degrees()[2]<12 else G.degrees(),flush=True)
        if G.is_constant():print("PASS full chart over characteristic",op.p,flush=True);break
    else:
        if G is None: print("UNFINISHED: all eliminants zero",flush=True);raise SystemExit(3)
        from qslib import singular
        # Keep the entire boundary and all guards, including the numerator of rho.
        pol=[{(e[1],e[2]):v for e,v in f.terms()} for f in Fs+[G]]
        gu=singular.poly({(e[1],e[2]):v for e,v in (t*g*local*(g+1)).terms()},["t","g"],op.p)
        scr=singular.ring(op.p,["t","g","iv"])+singular.ideal(pol,["t","g"],op.p)
        scr+="I=I,iv*("+gu+")-1;ideal G=std(I);"+singular.emit("G","G")
        ans=singular.run(scr,timeout=4,max_rss_gb=1)
        print(ans.summary(),flush=True)
        if not ans.ok or ans.value("G")!="1":
            print("UNFINISHED",ans.value("G") if ans.ok else "",flush=True);raise SystemExit(3)
        print("PASS full boundary on the real domain g>0",flush=True)
    raise SystemExit(0)
B=[]
for i,j in combinations(range(len(F)),2):
    if len(B)>=op.first:break
    res=strip(F[i].resultant(F[j],"t"),fac)
    if not res: continue
    print("T elim",i,j,"size",len(res),"degrees",res.degrees(),flush=True)
    if op.factor:print("factors",[(str(f) if len(f)<15 else f.degrees(),e) for f,e in res.factor()[1]],flush=True)
    B.append(res)
G=None
pairs=list(combinations(range(len(B)),2))
if op.anchors:pairs=[(0,int(j)) for j in op.anchors.split(",")]
if op.shuffle:
    from random import Random
    Random(79).shuffle(pairs)
    pairs=[(0,1)]+pairs
for k,(i,j) in enumerate(pairs):
    if k>=op.second:break
    res=B[i].resultant(B[j],"l")
    if not res:print("zero",i,j,flush=True);continue
    lo=min(e[2] for e,v in res.terms());hi=int(res.degrees()[2])
    res=res//g**lo
    if op.write_exact and k==0:
        from math import gcd,lcm
        from pathlib import Path
        cs={e[2]:v for e,v in res.terms()}
        den=lcm(*(int(v.q) for v in cs.values()))
        coeff=[int(cs[i].p)*(den//int(cs[i].q)) if i in cs else 0 for i in range(hi-lo+1)]
        content=gcd(*coeff)
        Path(op.write_exact).write_text("\n".join(str(c//content) for c in coeff)+"\n")
    G=res if G is None else G.gcd(res)
    print("l elim",i,j,"endpoints",lo,hi,"gcd",G.degrees(),flush=True)
    if G.is_constant():break
if G is not None:
    if 0<G.degrees()[2]<150: print("survivors",[(str(f) if len(f)<12 else f.degrees(),e) for f,e in G.factor()[1]],flush=True)
    elif G.is_constant(): print("PASS unit at characteristic",op.p,flush=True)
if op.certificate:
    assert op.p==0 and len(B)>=6 and G is not None
    from flint import nmod_mpoly_ctx
    pr=40009
    mc=nmod_mpoly_ctx.get(("rr","t","g","l"),pr)
    def red(f):
        return mc.from_dict({e:int(v.p)*pow(int(v.q),-1,pr)%pr for e,v in f.terms()})
    r5=red(B[0]).resultant(red(B[5]),"l")
    assert r5
    surviving=[]
    for f,_ in G.factor()[1]:
        ff=red(f)
        assert ff.degrees()==f.degrees()
        if not r5%ff:surviving.append(f)
    print("exact candidates",list(map(str,surviving)),flush=True)
    allowed=[4*g+1,8*g+3,4*g**2-4*g+5,20*g**2-24*g+3,
             400320*g**7-1016928*g**6+840032*g**5-307408*g**4+48500*g**3-826*g**2-382*g+3]
    assert all(any(f*a.leading_coefficient()==a*f.leading_coefficient() for a in allowed) for f in surviving)
    print("PASS: finite rational irreducible candidate set, preserving all required factors",flush=True)
