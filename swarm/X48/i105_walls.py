# Last updated 2026-11-27 12:25 by X48
"""The two selected-minor walls with R a unit, in the same adapted equations."""
import argparse
from functools import lru_cache
from itertools import combinations

from flint import nmod_poly
from qslib import msolve
from i105_exact import P, FREE, Laurent, SCRATCH, det3
from i105_adapted import get_system
from i105_geometry import primitive, shape
from i105_cover import singular_control


def h_reduce(ring):
    h = nmod_poly([0,1],P)
    bound = 32*h**4-16*h**2-3
    hinv = (32*h**3-16*h)*pow(3,-1,P)
    assert (h*hinv)%bound == 1

    @lru_cache(maxsize=None)
    def powers(k):
        return (h if k>=0 else hinv).pow_mod(abs(k),bound).coeffs()

    def apply(f):
        acc = {}
        for m,c in f.to_dict().items():
            for i,b in enumerate(powers(m[0]-m[2])):
                n=(i,m[1],0,*m[3:])
                acc[n]=(acc.get(n,0)+int(c)*int(b))%P
        return ring.ctx.from_dict({m:c for m,c in acc.items() if c})
    return apply


def descend_sign(f,ring,names=("ps","e5_1","e6_4")):
    """Rescale the specified coordinates by h and descend to u=h^2."""
    jh=ring.names.index("ph")
    scaled=[ring.names.index(n) for n in names]
    terms=f.to_dict()
    weights={m:m[jh]+sum(m[j] for j in scaled) for m in terms}
    assert len({w%2 for w in weights.values()})==1
    shift=min(weights.values())
    reduced={m[:jh]+((weights[m]-shift)//2,)+m[jh+1:]:c for m,c in terms.items()}
    assert len(reduced)==len(terms)
    return ring.ctx.from_dict(reduced)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("wall",choices=["A1","A2"])
    ap.add_argument("--generate",action="store_true")
    ap.add_argument("--singular",action="store_true")
    ap.add_argument("--inspect",action="store_true")
    ap.add_argument("--a1-square",action="store_true")
    ap.add_argument("--at",type=int,nargs=2)
    ap.add_argument("--s",type=int)
    ap.add_argument("--line",type=int,nargs=4)
    ap.add_argument("--project",type=int,default=0,
                    help="keep minors meeting this many of the smallest independent row triples")
    ap.add_argument("--triple",type=int,nargs=3,action="append",default=[],
                    help="project using these explicit normal row triples")
    ap.add_argument("--rows",type=int,nargs=4,action="append",default=[])
    ap.add_argument("--timeout",type=int,default=100)
    ap.add_argument("--guard-weight",type=int,default=16)
    ap.add_argument("--linalg",type=int,choices=[2,44],default=44)
    ap.add_argument("--mode",choices=["g1","g2"],default="g1")
    args=ap.parse_args()
    if args.a1_square and not (args.wall=="A1" and (args.project or args.triple)):
        ap.error("--a1-square requires projected A1 equations")
    ring=Laurent((*FREE,"y0","y1","y2"),P)
    h,s=ring.v["ph"],ring.v["ps"]
    small=Laurent(FREE,P)
    c,q,x,_=get_system(small,None)
    images=[ring.v[n] for n in small.names]
    if args.wall=="A1":
        images[small.names.index("e3_1")]=17*pow(3,-1,P)*h*h*s+8*h*s*s+5*pow(3,-1,P)*s+ring.v["ih"]*s*s
        names=["ph","ps","e5_1","e6_4"]
        normalize=ring.norm
        cut=ring.zero
    else:
        names=["ph","ps",*FREE]
        normalize=h_reduce(ring)
        cut=32*h**4-16*h**2-3
    def conv(f):
        return normalize(f.compose(*images))
    guard=primitive(conv(x[-1]),ring)
    if args.project or args.triple:
        c=[[conv(f) for f in row[:3]] for row in c]
        q=list(map(conv,q))
        if args.wall=="A2":
            class Quotient:
                @staticmethod
                def norm(f):
                    return ring.norm(normalize(f))
            quotient=Quotient()
        else:
            quotient=ring
        active=[i for i,row in enumerate(c) if any(row) or q[i]]
        if args.inspect:
            for i in active:
                print("row",i,[(len(f),f.total_degree()) for f in [*c[i],q[i]]],flush=True)
        triples=sorted(combinations(active,3),key=lambda ids:sum(len(f) for i in ids for f in c[i]))

        @lru_cache(maxsize=None)
        def minor(ids):
            return det3([c[i] for i in ids],quotient)

        if args.triple:
            keep=[tuple(sorted(ids)) for ids in args.triple]
            assert all(len(set(ids))==3 and set(ids)<=set(active) and minor(ids) for ids in keep)
        else:
            keep=[]
            for ids in triples:
                if minor(ids):
                    keep.append(ids)
                    if len(keep)==args.project:
                        break
        sets={tuple(sorted((*ids,i))) for ids in keep for i in active if i not in ids}
        sets.update(tuple(sorted(ids)) for ids in args.rows)
        fs=[]
        factors = [p for p,_ in guard.factor()[1]] if args.wall=="A1" else []
        for ids in sorted(sets):
            f=quotient.norm(sum(((-1)**(j+1)*q[i]*minor(ids[:j]+ids[j+1:])
                                 for j,i in enumerate(ids) if q[i]),ring.zero))
            if not f:
                continue
            f=primitive(f,ring)
            for p in factors:
                while True:
                    q0,r=divmod(f,p)
                    if r:
                        break
                    f=q0
            if args.inspect:
                print("minor",ids,"terms",len(f),"degrees",f.degrees(),
                      "slots",sorted({(m[5],m[6]) for m in f.to_dict()}),flush=True)
            fs.append(f)
        print("projected using triples",keep,flush=True)
        if args.inspect and args.wall=="A1":
            supports=[[tuple(m[i] for i in (0,1,5,6)) for m in f.to_dict()]
                      for f in [*fs,guard]]
            for bj,cj in [(0,0),(0,1),(1,0),(1,1)]:
                parities=[len({(u+v+bj*w+cj*x)%2 for u,v,w,x in support})
                          for support in supports]
                print("sign weights h,s,b,c",(1,1,bj,cj),"parities",parities,flush=True)
    else:
        v=[ring.v[f"y{j}"] for j in range(3)]
        fs=[primitive(conv(z)+sum((conv(f)*a for f,a in zip(row,v) if f),ring.zero),ring)
            for row,z in zip(c,q)]
        names.extend(["y0","y1","y2"])
    fs=[f for f in [*fs,cut] if f]
    base=h*s
    if args.a1_square:
        fs=[descend_sign(f,ring) for f in fs]
        guard=descend_sign(guard,ring)
        print("square chart ph=h^2 ps=s/h e5_1=b/h e6_4=c/h",flush=True)
    if args.at or args.s:
        p=list(ring.ctx.gens())
        values = list(enumerate(args.at)) if args.at else [(1,args.s)]
        for j,value in values:
            print("specializing",ring.names[j],value)
            p[j]=ring.ctx.constant(value)
        fs=[f.compose(*p) for f in fs]
        base,guard=(a.compose(*p) for a in [base,guard])
        names=[n for n in names if n not in {ring.names[j] for j,_ in values}]
    if args.line:
        assert not (args.at or args.s)
        h0,h1,s0,s1=args.line
        images=list(ring.ctx.gens())
        images[:2]=[h0+h1*h,s0+s1*h]
        fs=[f.compose(*images) for f in fs]
        base,guard=(f.compose(*images) for f in [base,guard])
        names.remove("ps")
    print("weighted wall",args.wall,"equations",[(len(f),f.total_degree()) for f in fs],
          "guard",shape(guard),flush=True)
    extra="".join("_m"+"".join(map(str,ids)) for ids in args.rows)
    extra+="".join("_t"+"".join(map(str,ids)) for ids in args.triple)
    if args.a1_square:
        extra+="_square"
    path=SCRATCH/f"i105_wall_{args.wall}_p{args.project}{extra}_g{args.guard_weight}.ms"
    if args.at or args.s or args.line:
        path=path.with_stem(path.stem+"_"+"_".join(map(str,args.at or args.line or [args.s])))
    if args.singular:
        singular_control(path,ring.ctx,fs,base*guard,names)
        return
    w=msolve.write_input(path,fs,P,names,guards=[base,guard],
                         guard_weight=args.guard_weight)
    print("input",w.sha256,flush=True)
    if args.generate:
        return
    r=msolve.run_msolve(path,timeout=args.timeout,threads=4,mode=args.mode,linalg=args.linalg,max_pairs=300)
    print(r.summary(),flush=True)
    if not r.answer.ok or (args.linalg==44 and not r.answer.is_unit):
        raise SystemExit(3)
    print("vdim",r.answer.vdim(),flush=True)


if __name__=="__main__":
    main()
