"""Three disjoint cases for the mixed complex phase of a first Jordan strain on a round axis."""

import argparse
from fractions import Fraction as Q

from nonzero_jordan import Local, build, direct, setup


def data(chart, cast, vals):
    d=vals["d"]
    td=cast(1) if chart=="resonant" else vals["t"]
    t=td/d
    r=vals["r"] if chart=="skew" else cast(0)
    if chart=="skew":
        j=r*vals["l"]
        h=(td-1)*vals["l"]/d-1/(2*d)
    else:
        j=vals["j"] if chart=="resonant" else cast(0)
        h=-1/d if chart=="resonant" else vals["h"]/d
    return d,r,t,[j,h,cast(0)]


def universal(chart,n,p,report=lambda *args:None):
    if chart=="resonant":
        base,roots=setup(["d","j","h"],p)
        Local.cast_base=staticmethod(base)
        Local.units=list(enumerate(roots[:2]))
        Local.modulus=None
        dc,jc,hc=map(Local.cast,roots)
        initial=build(4,Local.cast,dc,Local.cast(1),Local.cast(0),1/dc,
                      [jc,hc/dc,Local.cast(0)],True,auto_s=True)
        first=[v.f for _,kind,j,v in initial[-1] if kind=="real" and j==1]
        assert len(first)==1 and first[0]//(roots[2]+1) and (first[0]//(roots[2]+1)).is_constant()
        assert not first[0]%(roots[2]+1)
    names={"skew":["r","t","d","l"],"axial":["t","d","h"],"resonant":["d","j"]}[chart]
    raw,roots=setup(names,p)
    Local.cast_base=staticmethod(raw)
    Local.units=[(i,roots[i]) for i,k in enumerate(names) if k in ["r","d","t","j"]]
    Local.modulus=None
    cast=Local.cast
    var=dict(zip(names,map(cast,roots)))
    d,r,t,extra=data(chart,cast,var)
    result=build(n,cast,d,cast(1),r,t,extra,True,auto_s=True)
    vals={"r":Q(2),"d":Q(2),"t":Q(3),"l":Q(1),"j":Q(2),"h":Q(3)}
    nd,nr,nt,nextra=data(chart,Q,vals)
    test=build(n,Q,nd,Q(1),nr,nt,nextra,True,auto_s=True)
    direct(n,Q(1),nr,nt,test)
    ref={(m,l,j):v for m,l,j,v in test[-1] if v}
    print("all original strain cross-derivative, divergence, and GS slots: PASS",flush=True)
    squares={"r":"rr", "j":"jj", "d":"g"}
    outnames=[squares.get(nm,nm) for nm in names]
    out,outroots=setup(outnames,p)
    ctx=out(0).context()
    point={k:int(vals[k]) for k in names}
    def project(f):
        dic={}
        for ex,v in f.terms():
            ee=list(ex)
            for i,nm in enumerate(names):
                if nm in squares:
                    assert ee[i]%2==0,(chart,nm,ee)
                    ee[i]//=2
            dic[tuple(ee)]=v
        return ctx.from_dict(dic)
    rows=[]
    for m,kind,j,v in result[-1]:
        scale=Q(1)
        for (i,_),e in zip(Local.units,v.e): scale*=vals[names[i]]**e
        assert v.f.subs(point)==raw(ref.get((m,kind,j),0)/scale)
        f=project(v.f)
        rows.append((m,kind,j,f))
        report(m,kind,j,f)
    guard=project(result[3][0].f)
    for i,_ in Local.units: guard*=outroots[i]
    return outnames,rows,guard


def main():
    par=argparse.ArgumentParser()
    par.add_argument("chart",choices=["skew","axial","resonant"])
    par.add_argument("--n",type=int,default=6)
    par.add_argument("--p",type=int,default=0)
    par.add_argument("--std",action="store_true")
    par.add_argument("--secs",type=int,default=10)
    par.add_argument("--forms",action="store_true")
    par.add_argument("--no-guard",action="store_true",help="test a stronger ideal without the localization")
    par.add_argument("--method",choices=["std","slimgb","sba"],default="std")
    opts=par.parse_args()
    def report(m,l,j,f): print(m,l,j,len(f),int(f.total_degree()),flush=True)
    names,rows,guard=universal(opts.chart,opts.n,opts.p,report)
    if opts.forms:
        for m,l,j,f in rows:
            if m<=5: print(m,l,j,f.factor(),flush=True)
    if opts.std:
        from qslib import singular
        rnames=names if opts.no_guard else names+["inv"]
        scr=singular.ring(opts.p,rnames,name="jring")+singular.ideal([f for _,_,_,f in rows])
        if not opts.no_guard: scr+="I=I,inv*("+singular.poly(guard)+")-1;"
        scr+="ideal G="+opts.method+"(I);"+singular.emit("G","G")
        ans=singular.run(scr,timeout=opts.secs,max_rss_gb=1.6)
        print(ans.summary(),flush=True)
        if not ans.ok: print('UNFINISHED: no basis returned',str(ans.error_lines[:2])[:200]);raise SystemExit(3)
        print('basis',ans.value('G'),flush=True)
    print('PASS',flush=True)


if __name__=="__main__": main()


def skew_generic(n,p):
    """Resolve the nonzero leading coefficient of the quartic relation in rho."""
    names,rows,guard=universal("skew",n,p)
    first=rows[0][3]
    ctx=first.context()
    rr,t,g,l=ctx.gens()
    c=first.derivative("rr")
    v=c*rr-first
    assert not c.derivative("rr") and not v.derivative("rr")
    units=[g,t,2*g-2*l+3,2*g+2*l-1,v]
    out=[]
    for m,k,j,f in rows[1:]:
        degree=int(f.degrees()[0])
        by_power=[{} for _ in range(degree+1)]
        for (i,et,eg,el),coef in f.terms():by_power[i][0,et,eg,el]=coef
        f=sum((ctx.from_dict(d)*v**i*c**(degree-i) for i,d in enumerate(by_power)),ctx.constant(0))
        if not f:continue
        for unit in units:
            while not f%unit:f=f//unit
        out.append((m,k,j,f))
    return out
