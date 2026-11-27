# Last updated 2026-11-27 10:03 by X48
"""The two selected-minor walls with R a unit, in the same adapted equations."""
import argparse
from functools import lru_cache
from itertools import combinations

from flint import nmod_poly
from qslib import msolve
from i105_exact import P, FREE, Laurent, SCRATCH, det3
from i105_adapted import get_system
from i105_geometry import primitive, shape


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


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("wall",choices=["A1","A2"])
    ap.add_argument("--generate",action="store_true")
    ap.add_argument("--at",type=int,nargs=2)
    ap.add_argument("--s",type=int)
    ap.add_argument("--line",type=int,nargs=4)
    ap.add_argument("--project",type=int,default=0,
                    help="keep minors meeting this many of the smallest independent row triples")
    ap.add_argument("--rows",type=int,nargs=4,action="append",default=[])
    ap.add_argument("--timeout",type=int,default=100)
    ap.add_argument("--guard-weight",type=int,default=16)
    ap.add_argument("--linalg",type=int,choices=[2,44],default=44)
    ap.add_argument("--mode",choices=["g1","g2"],default="g1")
    args=ap.parse_args()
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
    if args.project:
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
        triples=sorted(combinations(active,3),key=lambda ids:sum(len(f) for i in ids for f in c[i]))

        @lru_cache(maxsize=None)
        def minor(ids):
            return det3([c[i] for i in ids],quotient)

        keep=[]
        for ids in triples:
            if minor(ids):
                keep.append(ids)
                if len(keep)==args.project: break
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
            fs.append(f)
        print("projected using triples",keep,flush=True)
    else:
        v=[ring.v[f"y{j}"] for j in range(3)]
        fs=[primitive(conv(z)+sum((conv(f)*a for f,a in zip(row,v) if f),ring.zero),ring)
            for row,z in zip(c,q)]
        names.extend(["y0","y1","y2"])
    fs=[f for f in [*fs,cut] if f]
    base=h*s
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
    path=SCRATCH/f"i105_wall_{args.wall}_p{args.project}{extra}_g{args.guard_weight}.ms"
    if args.at or args.s or args.line:
        path=path.with_stem(path.stem+"_"+"_".join(map(str,args.at or args.line or [args.s])))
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
