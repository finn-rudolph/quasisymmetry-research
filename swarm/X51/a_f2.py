# Last updated 2026-11-27 14:59 by X51
"""F's leading order-two obstruction on the principal pole chart."""
import argparse
from itertools import combinations
from pathlib import Path

from flint import nmod_mpoly_ctx
from a_face import face, NORMAL
from a_residue import P, Laurent
from i105_order2 import normalized_direction, load_normal
from i105_exact import FREE
from qslib import msolve

LANE=Path(__file__).resolve().parent
BASE=("e3_1","e4_2")


def geometry(prime=None):
    q, rows=face()
    r=Laurent(BASE,prime)
    h,s,ih,iss,b,e42=r.ctx.gens()
    x0=[h,s,ih,iss,b,-h*h*s,r.zero,e42,h**3*s,r.zero]
    assert len(x0)==len(q.names)
    den, nums=normalized_direction()
    _, _, normal, *_=load_normal(Laurent(FREE))
    r48=Laurent(FREE)
    z48=r48.names.index("e5_1")
    e64=(3*h**4*(e42+4*h**4*s+s+b)+11*h**6*s+5*h**6*b)/4

    def evaluate(f, image):
        if prime is None:
            return r.norm(f.compose(*image))
        c=nmod_mpoly_ctx.get(f.context().names(),prime,"degrevlex")
        fp=c.from_dict({e:int(v.p)*pow(int(v.q),-1,prime)%prime for e,v in f.to_dict().items()})
        return r.norm(fp.compose(*image))

    def coefficient(f,n):
        return r48.ctx.from_dict({e:c for e,c in f.to_dict().items() if e[z48]==n})

    assert den.degrees()[z48]==0
    x48=[h,s,ih,iss,b,r.one,e64]
    R=evaluate(den,x48)
    tangent=[]
    for name in NORMAL[:-1]:
        f=nums[normal.index(name)]
        print("normal",name,"z degree",f.degrees()[z48],flush=True)
        assert f.degrees()[z48]<=1
        tangent.append(evaluate(coefficient(f,1),x48))
    tangent.append(R)
    idx=[q.names.index(n) for n in NORMAL]
    J=[]
    Q=[]
    for lab,f in rows.items():
        assert not evaluate(f,x0),lab
        deriv=[f.derivative(i) for i in idx]
        row=[evaluate(g,x0) for g in deriv]
        assert not r.norm(sum((a*b for a,b in zip(row,tangent)),r.zero)),lab
        term=sum((evaluate(g.derivative(idx[j]),x0)*tangent[i]*tangent[j]
                  * (r.inv(r.ctx.constant(2)) if i==j else r.one)
                  for i,g in enumerate(deriv) for j in range(i,len(idx))),r.zero)
        J.append(row)
        Q.append(r.norm(term))
    print("exact tangent and boundary verified" if prime is None else "modular tangent and boundary verified",
          len(J),"rows; R terms",len(R),flush=True)
    return r,J,Q,R,list(rows),tangent


def det(rows):
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**j*a*det([r[:j]+r[j+1:] for r in rows[1:]])
               for j,a in enumerate(rows[0]) if a)


def obstruction(r,J,Q,R,limit):
    seen=set()
    matrix=[]
    for vals in (a+[b] for a,b in zip(J,Q)):
        assert len(vals)==4
        terms=[e for f in vals for e in r.norm(f).monoms()]
        if not terms:
            continue
        a=min(e[0]-e[2] for e in terms)
        b=min(e[1]-e[3] for e in terms)
        h,s,ih,iss,*_=r.ctx.gens()
        common=h**max(-a,0)*ih**max(a,0)*s**max(-b,0)*iss**max(b,0)
        normalized=[r.norm(f*common) for f in vals]
        lc=next(f.leading_coefficient() for f in normalized if f)
        key=tuple(r.norm(f*pow(int(lc),-1,P)) for f in normalized)
        signature=tuple(map(str,key))
        if signature not in seen:
            seen.add(signature)
            matrix.append(list(key))
    matrix.sort(key=lambda row:sum(map(len,row)))
    print("distinct rows",len(matrix),"selected",min(limit,len(matrix)),flush=True)
    seen=set()
    for comb in combinations(matrix[:limit],4):
        f=r.norm(det(list(comb)))
        if not f:
            continue
        while True:
            d,rem=r.divide(f,R)
            if rem:
                break
            f=d
        f=r.clear(f)[0]
        h,s,*_=r.ctx.gens()
        mh=min(e[0] for e in f.monoms())
        ms=min(e[1] for e in f.monoms())
        f=f/(h**mh*s**ms)
        f*=pow(int(f.leading_coefficient()),-1,P)
        key=str(f)
        if key not in seen:
            yield f
            seen.add(key)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--exact",action="store_true")
    p.add_argument("--line",action="store_true")
    p.add_argument("--generate",action="store_true")
    p.add_argument("--singular",action="store_true")
    p.add_argument("--limit",type=int,default=10)
    p.add_argument("--timeout",type=int,default=100)
    p.add_argument("--guard-weight",type=int,default=4)
    args=p.parse_args()
    r,J,Q,R,labels,tangent=geometry(None if args.exact else P)
    if args.exact:
        return
    polynomials=list(obstruction(r,[row[:-1] for row in J],Q,R,args.limit))
    if not polynomials:
        raise SystemExit(3)
    h,s,ih,iss,b,e42=r.ctx.gens()
    guard=h*s*r.clear(R)[0]
    used=[n for n in r.names if n not in ("ih","is")]
    if args.line:
        image=[3+5*h,7+11*h,r.zero,r.zero,b,e42]
        polynomials=[f.compose(*image) for f in polynomials]
        guard=guard.compose(*image)
        used.remove("ps")
    print("quadratic inputs",len(polynomials),"term range",(min(map(len,polynomials)),max(map(len,polynomials))),
          "guard terms",len(guard),flush=True)
    path=LANE/"scratch"/f"F2_{'line' if args.line else 'plane'}_{args.limit}_g{args.guard_weight}.ms"
    if args.singular:
        from i105_cover import singular_control
        singular_control(path,r.ctx,polynomials,guard,used)
        return
    written=msolve.write_input(path,polynomials,P,used,guards=[guard],guard_weight=args.guard_weight)
    print("input",written.sha256,flush=True)
    if not args.generate:
        run=msolve.run_msolve(path,mode="g2",linalg=2,threads=4,timeout=args.timeout)
        print(run.summary(),flush=True)
        if not run.answer.ok:
            raise SystemExit(3)
        print("unit",run.answer.is_unit,"dimension/length",run.answer.vdim(),flush=True)


if __name__=="__main__":
    main()
