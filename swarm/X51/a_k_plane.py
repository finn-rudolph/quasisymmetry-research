# Last updated 2026-11-27 15:28 by X51
"""A2 on the tangent-zero graph. Exact common linear row, modular binary pencils."""
import argparse
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from flint import nmod_mpoly_ctx
from a_face import face, NORMAL
from a_f2 import geometry, det
from a_residue import P, Laurent
from qslib import msolve, singular

LANE=Path(__file__).resolve().parent


def f_columns():
    r,J,_,R,labels,tangent=geometry()
    q,S=face()
    literal=[j for j in range(len(labels)) if labels[j] not in ("P5","gT-UP5")]
    assert labels==list(S)
    return r,R,[J[j] for j in literal],[S[labels[j]] for j in literal],q,[labels[j] for j in literal]


class Graph:
    """Specialize to K∞ with unit row scaling of the Laurent polynomials."""
    def __init__(self):
        self.r=Laurent(("e3_1","e4_2"),P)
        h,s,ih,iss,b,e42=self.r.ctx.gens()
        b0=(17*h*h*s+24*h*s*s+5*s+3*s*s*ih)/3
        self.img=[h,s,ih,iss,b0,e42]
        self.ctx=nmod_mpoly_ctx.get(["hh","xx","Y"],P,"degrevlex")
        self.h,self.x,self.y=self.ctx.gens()
        self.num=-32*self.h**3*(self.h**2+1)
        self.den=3*(16*self.h**2+1)
        self.units=[self.h,self.h**2+1,16*self.h**2+1]
        self.guard=self.h*(self.h**2+1)*(16*self.h**2+1)

    @lru_cache(maxsize=None)
    def power(self,typ,k):
        return (self.h,self.num,self.den,self.x)[typ]**k

    def apply(self,entries):
        fs=[self.r.evaluate(self.r.reduce(a),self.img) for a in entries]
        exps=[e for f in fs for e in f.monoms()]
        if not exps:
            return [self.ctx.constant(0) for f in fs]
        lo_h=min(e[0]-e[2] for e in exps)
        lo_s=min(e[1]-e[3] for e in exps)
        hi_s=max(e[1]-e[3] for e in exps)
        out=[]
        for f in fs:
            value=self.ctx.constant(0)
            for (h,s,ih,iss,b,x),c in f.to_dict().items():
                assert not b
                value+=int(c)*self.power(0,h-ih-lo_h)*self.power(1,s-iss-lo_s)*self.power(2,hi_s-s+iss)*self.power(3,x)
            out.append(value)
        return self.remove_units(out)

    def remove_units(self,entries):
        out=entries.copy()
        if not any(out):
            return out
        for u in self.units:
            while True:
                quot=[]
                for f in out:
                    a,b=divmod(f,u)
                    if b:
                        break
                    quot.append(a)
                else:
                    out=quot
                    continue
                break
        return out


def run_test(graph,stem,rows,guard,timeout=90,singular_slice=None):
    g=graph
    rows=[f for f in rows if f]
    vs=[n for j,n in enumerate(g.ctx.names()) if any(f.degrees()[j]>0 for f in [*rows,guard])]
    path=LANE/"scratch"/f"Kpole_{stem}.ms"
    if singular_slice is not None:
        from i105_cover import singular_control
        image=[g.ctx.constant(singular_slice),g.x,g.y]
        rows=[f.compose(*image) for f in rows]
        guard=guard.compose(*image)
        singular_control(path,g.ctx,rows,guard,[n for n in vs if n!="hh"])
        return
    if not rows:
        print(stem,"zero ideal",flush=True)
        return
    w=msolve.write_input(path,rows,P,vs,guards=[guard])
    print(stem,"input",w.sha256,"rows",len(rows),"degree bound",max(f.total_degree() for f in rows),flush=True)
    a=msolve.run_msolve(path,mode="g2",linalg=2,threads=4,timeout=timeout)
    print(stem,a.summary(),flush=True)
    if not a.answer.ok:
        raise SystemExit(3)
    print("length",a.answer.vdim(),flush=True)
    if not a.answer.is_unit:
        for f in a.answer.basis:
            if len(str(f))<150:
                print(f)
    return a.answer


def strip_pivot(entries, factors):
    out=entries
    for divisor in factors:
        while any(out):
            values=[divmod(f,divisor) for f in out]
            if any(remainder for _,remainder in values):
                break
            out=[f for f,_ in values]
    return out


def rank_pivot(graph,J,choice):
    i,j,k,l=choice
    a,b=graph.apply(J[i]),graph.apply(J[j])
    return graph.remove_units([a[k]*b[l]-a[l]*b[k]])[0]


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--pivot",type=int,nargs=4,default=[0,1,0,1])
    p.add_argument("--previous",type=int,nargs=4,action="append",default=[])
    p.add_argument("--rank",action="store_true")
    p.add_argument("--cover",action="store_true")
    p.add_argument("--project", action="store_true")
    p.add_argument("--projection-limit", type=int, default=36)
    args=p.parse_args()
    r,R,J,S,q,labels=f_columns()
    graph=Graph()
    ind=[q.names.index(n) for n in NORMAL]
    h,s,ih,iss,b,x=r.ctx.gens()
    base=[h,s,ih,iss,b,-h*h*s,r.zero,x,h**3*s,r.zero]
    B=[]
    row_a,row_b,col_a,col_b=args.pivot
    perm=[col_a,col_b,*[j for j in range(4) if j not in (col_a,col_b)]]
    if args.rank or args.cover:
        for row in J:
            B.append(graph.apply(row))
        minors=[]
        augmented=[]
        for pairs in combinations(range(len(B)),2):
            for columns in combinations(range(4),2):
                m=det([[B[i][j] for j in columns] for i in pairs])
                if m:
                    m=graph.remove_units([m])[0]
                    cell=(len(m),pairs,columns,m)
                    augmented.append(cell)
                    if 3 not in columns:
                        minors.append(cell)
        if args.cover:
            first=rank_pivot(graph,J,(0,1,0,1))
            def score(record):
                terms,_,_,f=record
                return (first.gcd(f).total_degree(),f.total_degree(),terms)
            candidates=sorted(augmented,key=score)
            chosen=[first]
            signatures=set()
            for position,(_,ij,kl,f) in enumerate(candidates[:16]):
                f=f*pow(int(f.leading_coefficient()),-1,P)
                signature=str(f)
                if signature in signatures:
                    continue
                signatures.add(signature)
                chosen.append(f)
                print("cover adds",(*ij,*kl),flush=True)
                ans=run_test(graph,"pivot_cover_"+str(position),chosen,graph.guard)
                if ans is not None and ans.is_unit:
                    return
            return
        for _,ij,kl,m in sorted(minors,key=lambda x:x[0])[:6]:
            print("pivot",ij,[labels[i] for i in ij],kl,"factors",
                  [(str(f) if len(f)<15 else len(f),n) for f,n in m.factor()[1]],flush=True)
        for label, recs in [("relative",minors),("augmented",augmented)]:
            gcd=recs[0][-1]
            for _,_,_,f in recs:
                gcd=gcd.gcd(f)
                if len(gcd)==1 and gcd.total_degree()==0:
                    break
            print(label,"minor gcd",gcd,flush=True)
            fs={str(f):f for _,_,_,f in recs}
            run_test(graph,label+"_rankdrop",list(fs.values()),graph.guard)
        return
    for i,(row,f) in enumerate(zip(J,S)):
        numerator=r.norm(det([J[k][:3] for k in (row_a,row_b,i)]))
        lam,rem=r.divide(numerator,R)
        assert not rem
        H=[r.evaluate(f.derivative(ind[j]).derivative(ind[k]),base) for j in perm for k in perm]
        B.append(graph.apply([*[row[j] for j in perm],lam,*H]))
    m,n=B[row_a],B[row_b]
    delta=det([m[:2],n[:2]])
    assert delta
    print("pivot labels",labels[row_a],labels[row_b],"columns",perm[:2],
          "pivot factorization",[(str(f) if len(f)<20 else len(f),k) for f,k in delta.factor()[1]],flush=True)
    D=graph.remove_units([delta])[0]
    factors=[f for f,_ in D.factor()[1]]
    cuts=[rank_pivot(graph,J,choice) for choice in args.previous]
    tag="_".join(map(str,args.pivot))+"_"+str(len(cuts))
    lam=[row[4] for row in B]
    run_test(graph,"ranklambda_"+tag,[*lam,*cuts],graph.guard*D)
    a,b=m[:2]
    c,d=n[:2]
    fun=lambda j:[-d*m[j]+b*n[j],c*m[j]-a*n[j]]
    z=graph.ctx.constant(0)
    uv=[[ *fun(2),delta,z],[ *fun(3),z,delta]]
    Q=[]
    for row in B:
        M=row[5:]
        coef=[]
        for u,vv in [(uv[0],uv[0]),(uv[0],uv[1]),(uv[1],uv[1])]:
            coef.append(sum(u[j]*vv[k]*M[4*j+k] for j in range(4) for k in range(4) if u[j] and vv[k]))
        Q.append(coef)
    C=[]
    for i,row in enumerate(B):
        A=Q[i]
        x,y=row[:2]
        top=[delta*v-(x*n[1]-y*n[0])*u-(y*m[0]-x*m[1])*w for v,u,w in zip(A,Q[row_a],Q[row_b])]
        C.append(top)
    active=sorted((i for i in range(len(C)) if any(C[i]) or lam[i]),key=lambda i:sum(map(len,C[i])))
    coeffs=[]
    for i,j in combinations(active,2):
        if lam[i] or lam[j]:
            abc=graph.remove_units([lam[i]*b-lam[j]*a for a,b in zip(C[i],C[j])])
            if any(abc):
                coeffs.append(strip_pivot(abc,factors))
    guard=graph.guard*D
    if args.project:
        resultants={}
        unique={}
        for row in coeffs:
            lc=next(f.leading_coefficient() for f in row if f)
            row=[pow(int(lc),-1,P)*f for f in row]
            unique[tuple(map(str,row))]=row
        coeffs=list(unique.values())
        coeffs.sort(key=lambda row:sum(map(len,row)))
        short=coeffs[:args.projection_limit]
        print("distinct pencil rows",len(coeffs),"projecting",len(short),flush=True)
        def insert(res):
            if res:
                res=strip_pivot(graph.remove_units([res]),factors)[0]
                res*=pow(int(res.leading_coefficient()),-1,P)
                resultants[str(res)]=res
        for (a,b,c),(d,e,f) in combinations(short,2):
            insert((c*d-a*f)**2-4*(c*e-b*f)*(b*d-a*e))
        for triple in combinations(short[:16],3):
            insert(det(list(triple)))
        g=None
        for f in resultants.values():
            g=f if g is None else g.gcd(f)
        if g:
            print("projector gcd",[(str(f) if len(f)<12 else len(f),k) for f,k in g.factor()[1]],flush=True)
        run_test(graph,"project_"+tag,[*resultants.values(),*cuts],guard)
        return
    for finite in [False,True]:
        polys=[a+2*b*graph.y+c*graph.y**2 if finite else c for a,b,c in coeffs]
        run_test(graph,f"pencil_{finite}_{tag}",[*polys,*cuts],guard,90)


if __name__=="__main__":
    main()
