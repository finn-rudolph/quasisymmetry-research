# Last updated 2026-11-27 12:25 by X48
"""Projected regular-rank quadratic obstruction on the rank divisor."""
import argparse
from functools import lru_cache,reduce
from itertools import combinations
from pathlib import Path

from qslib import msolve,singular
from i105_cover import singular_control
from i105_exact import FREE,P,Laurent,SCRATCH
from i105_geometry import primitive,read_polys,shape
from i105_k0_chart import substitute
from i105_order2 import load_normal,normalized_direction,rank_minors
from i105_walls import descend_sign


def pivot_study(candidates,basis,tangent,checked):
    ans=msolve.read_answer(basis,mode="g2")
    assert ans.ok and not ans.is_unit and ans.char==P
    script=f"ring cc={P},({','.join(ans.variables)}),dp;\n"
    script+="ideal ii="+",\n".join(ans.basis)+";\nattrib(ii,\"isSB\",1);\n"
    script+="print(\"projected dim\"); print(dim(ii));\n"
    pivots=dict(candidates)
    tested=",\n".join(str(pivots[ids]) for ids in checked)
    script+=f"ideal pp={tested};\n"
    script+="print(\"selected pivots fail dim\"); print(dim(std(ii+pp)));\n"
    script+="ideal tt="+",\n".join(map(str,tangent))+";\n"
    script+="print(\"normalized tangent zero dim\"); print(dim(std(ii+tt)));\n"
    script+="int le=vdim(std(ii+ideal(e5_1)));\n"
    script+="print(\"section at B=0 length\"); print(le);\n"
    if all("e5_1" not in str(f) for f in ans.basis):
        script+="""
print("normalized tangent nilpotence (1 means zero on all support)");
for (int j=1; j<=size(tt); j++)
{
  poly ff=reduce(tt[j],ii);
  poly vv=1;
  for (int k=1; k<=le; k++) { vv=reduce(vv*ff,ii); }
  print(vv==0);
}
"""
    control=singular.run(script,timeout=60,script_path=SCRATCH/"i105_R2D0_pivots.sing")
    if not control.ok:
        raise RuntimeError(control.output)
    print(control.output.strip(),flush=True)


def strip(f,guard):
    """Remove every factor whose zero lies outside the guard."""
    if f:
        while (common:=f.gcd(guard)).total_degree():
            f/=common
    return f


def curve_charts(ring,R):
    h,s,a=(ring.v[n] for n in ("ph","ps","e3_1"))
    js,ja=(ring.names.index(n) for n in ("ps","e3_1"))
    guard=h*(h*h+1)*(16*h*h+1)
    s_den=3*(16*h*h+1)
    s_num=-32*h**3*(h*h+1)

    def restrict_s(f):
        return primitive(substitute(ring.clear(f)[0],js,s_num,s_den,ring),ring)

    factors=[f for f,_ in restrict_s(R).factor()[1]]
    if len(factors)!=2:
        raise ValueError("expected two affine components of R on D=0")
    for factor in factors:
        assert factor.degrees()[ja]==1
        a_den=factor.derivative(ja)
        assert not strip(a_den,guard).total_degree()
        a_num=a*a_den-factor

        def on_chart(f,a_num=a_num,a_den=a_den):
            restricted=primitive(substitute(restrict_s(f),ja,a_num,a_den,ring),ring)
            return strip(restricted,guard)

        yield factor,on_chart,guard


def generic_chart(ring,R):
    c=ring.v["e6_4"]
    jc=ring.names.index("e6_4")
    assert R.degrees()[jc]==1
    den=R.derivative(jc)
    num=c*den-R
    base=ring.v["ph"]*ring.v["ps"]*den

    def on_chart(f):
        projected=substitute(ring.clear(f)[0],jc,num,den,ring)
        return strip(primitive(projected,ring),base)

    return R,on_chart,base


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("branch",choices=["0","1","offD"])
    p.add_argument("--triples",type=int,default=3)
    p.add_argument("--triple",type=int,nargs=3,action="append",default=[])
    p.add_argument("--pivot-study",type=Path)
    p.add_argument("--at",type=int,help="fix the original value of h")
    p.add_argument("--guard-weight",type=int,default=1)
    p.add_argument("--generate",action="store_true")
    p.add_argument("--singular",action="store_true")
    p.add_argument("--timeout",type=int,default=75)
    p.add_argument("--mode",choices=["g1","g2"],default="g2")
    p.add_argument("--linalg",type=int,choices=[2,44],default=2)
    args=p.parse_args()
    ring=Laurent(FREE,P)
    R,n=normalized_direction()
    R=ring.reduce(R)
    n=list(map(ring.reduce,n))
    _,_,_,matrix,_,active,cols,*_=load_normal(ring)
    q=read_polys("i105_order2_wide.pkl",ring)
    on_curve=args.branch!="offD"
    if on_curve:
        factor,on_chart,base=list(curve_charts(ring,R))[int(args.branch)]
        variables=["ph",*FREE[1:]]
    else:
        factor,on_chart,base=generic_chart(ring,R)
        variables=["ph","ps",*FREE[:2]]
    names=[n for n in variables if n!="ph"]

    def descend(f):
        return descend_sign(f,ring,names)

    print("rank divisor branch",args.branch,shape(factor),flush=True)
    tangent=[on_chart(n[j]) for j in cols]
    common=reduce(lambda f,g:f.gcd(g),tangent)
    assert common
    print("common tangent factor",shape(common),flush=True)
    guard=base*common
    # Clearing a Laurent unit on each formed determinant preserves zero sets.
    # Keep the common quadratic factor until the complete augmented sum is formed.
    d={}
    for ids,f in rank_minors(matrix,active,cols,ring).items():
        v,remainder=ring.divide(f,R)
        assert not remainder
        d[ids]=v
    restricted={ids:f0 for ids,f in d.items() if (f0:=on_chart(f))}
    candidates=sorted((len(f),ids) for ids,f in restricted.items())
    keep=[ids for _,ids in candidates[:args.triples]]
    keep.extend(tuple(sorted(ids)) for ids in args.triple)
    if args.pivot_study:
        pivot_study([(ids,descend(restricted[ids])) for ids in keep],args.pivot_study,
                    [descend(f/common) for f in tangent if f],keep)
        return
    print("projecting with divided triples",keep,flush=True)
    supports={tuple(sorted((*ids,i))) for ids in keep for i in active if i not in ids}

    @lru_cache(maxsize=None)
    def obstruction(ids):
        f=ring.norm(sum(((-1)**k*q[i]*d[ids[:k]+ids[k+1:]] for k,i in enumerate(ids)
                         if q[i] and ids[:k]+ids[k+1:] in d),ring.zero))
        f=on_chart(f)
        qu,remainder=divmod(f,common**2)
        assert not remainder,ids
        return strip(qu,guard)

    rows=[descend(f) for ids in sorted(supports) if (f:=obstruction(ids))]
    guards=[ring.v["ph"]*descend(base)]
    if common.total_degree():
        guards.append(descend(common))
    if args.at is not None:
        vals=list(ring.ctx.gens())
        vals[0]=ring.ctx.constant(args.at**2%P)
        rows=[f.compose(*vals) for f in rows]
        guards=[f.compose(*vals) for f in guards]
        variables.remove("ph")
    print("chart u=h^2 and h-scaled coordinates",names,[shape(f) for f in guards],flush=True)
    print("equations",[(len(f),f.total_degree()) for f in rows],flush=True)
    tag=f"{args.branch}_t{args.triples}_g{args.guard_weight}"
    tag+="".join("_t"+"_".join(map(str,ids)) for ids in args.triple)
    if args.at is not None:
        tag+=f"_h{args.at}"
    path=SCRATCH/f"i105_R2D0_{tag}.ms" if on_curve else SCRATCH/f"i105_R2D_{tag}.ms"
    if args.singular:
        singular_control(path,ring.ctx,rows,reduce(lambda f,g:f*g,guards,ring.one),variables)
        return
    w=msolve.write_input(path,rows,P,variables,guards=guards,guard_weight=args.guard_weight)
    print("input sha256",w.sha256,flush=True)
    if args.generate:
        return
    ans=msolve.run_msolve(path,timeout=args.timeout,threads=4,mode=args.mode,
                         linalg=args.linalg,max_pairs=300)
    print(ans.summary(),flush=True)
    if not ans.answer.ok or (args.linalg==44 and not ans.answer.is_unit):
        raise SystemExit(3)
    print("vdim",ans.answer.vdim(),flush=True)


if __name__=="__main__":
    main()
