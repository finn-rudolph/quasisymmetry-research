# Last updated 2026-11-27 15:28 by X51
"""Transverse rank on the two vertical A2 residue graphs."""
import argparse
from itertools import combinations

from flint import nmod_mpoly_ctx, nmod_mat, nmod_poly
from a_face import face
from a_f2 import det, LANE
from a_residue import P
from qslib import msolve


def matrix(which, h):
    q, rows=face()
    names=["ps","is","e3_1","e4_2"]
    r=nmod_mpoly_ctx.get(names,P,"degrevlex")
    s,iss,b,e42=r.gens()
    inv8=pow(8,-1,P)
    c=r.constant((-h*pow(4,-1,P))%P) if which==1 else -s/2
    w=h*s/2+(r.constant(1)/16 if which==1 else r.constant(3)/8)
    image=[r.constant(h),s,r.constant(pow(h,-1,P)),iss,b,c,r.constant(which*inv8),e42,w,r.constant(0)]

    src=nmod_mpoly_ctx.get(q.names,P,"degrevlex")

    def evaluate(f):
        fp=src.from_dict({e:int(v.p)*pow(int(v.q),-1,P)%P for e,v in f.to_dict().items()})
        value=fp.compose(*image)
        out={}
        for (a,j,*rest),coef in value.to_dict().items():
            power=a-j
            mon=(max(power,0),max(-power,0),*rest)
            out[mon]=(out.get(mon,0)+coef)%P
        return r.from_dict({e:c for e,c in out.items() if c})

    result=[]
    for key,f in rows.items():
        assert not evaluate(f),key
        derivative=[f.derivative(q.names.index(n)) for n in ("e3_2","e3_3","e4_4","Z")]
        derivative.append(f.derivative(0)-q.v["ih"]**2*f.derivative(2))
        result.append([evaluate(a) for a in derivative])
    return r,result


def main():
    p=argparse.ArgumentParser()
    p.add_argument("d",type=int,choices=[1,3])
    p.add_argument("--generate",action="store_true")
    args=p.parse_args()
    roots=nmod_poly([1,0,4],P).roots()
    assert len(roots)==2
    for h,_ in roots:
        h=int(h)
        r,M=matrix(args.d,h)
        print("d",args.d,"/8, h",h,"normal rows",len(M),flush=True)
        for s,b,e42 in [(7,11,17),(1,3,4),(17,1,23)]:
            at=(s,pow(s,-1,P),b,e42)
            A=nmod_mat([[int(f(*at)) for f in row] for row in M],P)
            print("sample",s,b,e42,"rank",A.rank(),flush=True)
        M=[row for row in M if any(row)]
        M.sort(key=lambda row:sum(map(len,row)))
        s,iss,b,e42=r.gens()
        polys={}
        # Unit in this subsystem already proves full rank.
        for rows in combinations(M[:12],5):
            f=det(list(rows))
            if f:
                exps=[e[0]-e[1] for e in f.monoms()]
                low=min(exps)
                if low<0:
                    f*=s**(-low)
                elif low>0:
                    f*=iss**low
                terms={}
                for (a,j,*rest),c in f.to_dict().items():
                    assert a-j>=0
                    key=(a-j,0,*rest)
                    terms[key]=(terms.get(key,0)+c)%P
                f=r.from_dict({e:c for e,c in terms.items() if c})
                if f:
                    f*=pow(int(f.leading_coefficient()),-1,P)
                    polys[str(f)]=f
        print("selected nonzero rank minors",len(polys),flush=True)
        if not polys:
            continue
        path=LANE/"scratch"/f"V{args.d}_{h}_rank.ms"
        w=msolve.write_input(path,list(polys.values()),P,["ps","e3_1","e4_2"],guards=[s])
        print("input",w.sha256,flush=True)
        if not args.generate:
            run=msolve.run_msolve(path,mode="g2",linalg=2,timeout=60,threads=4)
            print(run.summary(),flush=True)
            if not run.answer.ok:
                raise SystemExit(3)
            print("vdim",run.answer.vdim(),flush=True)


if __name__=="__main__":
    main()
