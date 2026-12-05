"""Compact scalar compatibility equations and an msolve input for a slope chart."""
import argparse
import json
from hashlib import sha256
from math import gcd,lcm
from flint import fmpq,fmpq_mpoly_ctx,fmpq_mpoly,Ordering
from qslib import msolve

from pole_paths import SCRATCH
from full_scalar import CTX


NAMES=("c","b","d","v","R","U","A")
RING=fmpq_mpoly_ctx.get(list(NAMES),Ordering.degrevlex)
c,b,d,v,R,U,A=RING.gens()


def primitive(p):
    if not p:return p
    num,den=0,1
    for q in p.coeffs():
        num,den=gcd(num,int(q.p)),lcm(den,int(q.q))
    return p/fmpq(num,den)


def exact_div(p,q):
    v,rem=divmod(p,q)
    assert not rem
    return v


def square_slope(p):
    data={}
    for m,q in p.to_dict().items():
        assert m[-1]%2==0
        data[m[:-1]+(m[-1]//2,)]=q
    return RING.from_dict(data)


def compact(source,depth):
    data=json.loads((SCRATCH/(source+".json")).read_text())
    ps={s:square_slope(fmpq_mpoly(x,CTX)) for s,x in data["rows"].items() if int(s.split("_h")[1])<=depth}
    if depth>=5:
        diff=exact_div(ps["Q5_h5"]-ps["C53_h5"],16*A)
        F=16*d*R+17*d*U+15*d+36*v*R**2-540*v*R*U+120*v*R-270*v*U**2+60*v*U-32*R-16*U
        assert 3*diff-(40*d+120*v*R+180*v-107)*ps["Q4_h4"]==-10*A*F
        ps["Q5_h5"]=F
        ps["Q4_h5"]=primitive(ps["Q4_h5"]-ps["C42_h5"])
        ps["C53_h5"]=primitive(ps["C53_h5"]-5*v*ps["C42_h5"])
        assert ps["Q4_h4"].degrees()[-1]==1
    return ps


def specialize(ps,cfg):
    sub=[RING.constant(fmpq(cfg[s])) if s in cfg else g for s,g in zip(NAMES,RING.gens())]
    return {k:q for k,p in ps.items() if (q:=primitive(p.compose(*sub)))}


def eval_fraction(p,index,num,den):
    degree=p.degrees()[index]
    if degree<=0:return p
    blocks={}
    for mon,q in p.to_dict().items():
        j=mon[index]
        m=list(mon); m[index]=0
        blocks.setdefault(j,{})[tuple(m)]=q
    out=RING.constant(0)
    for j,ls in blocks.items():
        out+=RING.from_dict(ls)*num**j*den**(degree-j)
    return primitive(out)


def strip(p,fs):
    for f in fs:
        if not f or f.is_constant():continue
        while p:
            q,rem=divmod(p,f)
            if rem:break
            p=q
    return primitive(p)


def eliminate(ps,index,row,gs):
    q=ps.pop(row);x=RING.gen(index)
    assert q.degrees()[index]==1
    den=q.derivative(index);num=den*x-q
    # Remove common factors which are already units on the chart.
    for guard in gs:
        while guard and not guard.is_constant():
            nn,rn=divmod(num,guard);dd,rd=divmod(den,guard)
            if rn or rd:break
            num,den=nn,dd
    previous=list(gs)
    gs[:]=[strip(eval_fraction(g,index,num,den),[]) for g in previous]+[den]
    for nm,p in list(ps.items()):
        val=strip(eval_fraction(p,index,num,den),gs)
        if val:ps[nm]=val
        else:del ps[nm]
    print("eliminated",NAMES[index],"by",row,"numerator/denominator lengths",len(num),len(den),flush=True)
    return num,den


def assemble(source,depth,physical,projection,cfg):
    ps=compact(source,depth)
    if physical:cfg=dict(cfg,b=0,c=0)
    gs=[v,A,A-1]
    ps=specialize(ps,cfg)
    active_guards=specialize({str(i):p for i,p in enumerate(gs)},cfg)
    if len(active_guards)!=len(gs):
        raise ValueError("requested specialization violates a slope-chart guard")
    gs=list(active_guards.values())
    if projection in ("d","dA"):
        eliminate(ps,NAMES.index("d"),"Q5_h5",gs)
    if projection=="dA":
        eliminate(ps,NAMES.index("A"),"Q4_h4",gs)
    return ps,gs


def write(source,depth,physical,projection,cfg,path,prime,weight):
    ps,gs=assemble(source,depth,physical,projection,cfg)
    for nm,p in ps.items():print(nm,len(p),"degree",p.total_degree(),flush=True)
    guard=RING.constant(1)
    for g in gs:
        if not g:raise ValueError("projected chart has zero denominator or guard")
        if g.is_constant():continue
        for f,m in g.factor()[1]:
            if divmod(guard,f)[1]:guard*=f
    info=msolve.write_input(path,list(ps.values()),prime,variables=list(NAMES),guards=[guard],
                            guard_weight=weight)
    lint=msolve.lint_file(path)
    assert lint.ok,lint.errors
    print("input",info.variables,info.n_polys,info.sha256,flush=True)
    return info


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("depth",type=int,choices=[5,6,7])
    ap.add_argument("--source",default="fullscalar")
    ap.add_argument("--physical",action="store_true")
    ap.add_argument("--project",choices=["none","d","dA"],default="none")
    ap.add_argument("--set",action="append",default=[])
    ap.add_argument("--prime",type=int,default=65521)
    ap.add_argument("--weight",type=int,default=4)
    ap.add_argument("--file",required=True)
    opt=ap.parse_args()
    write(opt.source,opt.depth,opt.physical,opt.project,dict(q.split("=") for q in opt.set),
          opt.file,opt.prime,opt.weight)
