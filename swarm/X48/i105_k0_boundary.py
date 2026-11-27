# Last updated 2026-11-27 13:12 by X48
"""Exact quadratic pencil on the candidate complex-h residue section."""
from functools import lru_cache
from itertools import combinations

from qslib import singular
from i105_exact import FREE,Laurent,SCRATCH,data,det3,integral
from i105_k0_chart import chart
from i105_order2 import evaluate_series,load_normal,row_operations


class ComplexLaurent(Laurent):
    """Q[H,S,S^-1,t] with the relation H^2=-1."""

    def norm(self,f):
        out={}
        for e,c in f.to_dict().items():
            k=(e[0]-e[2])%4
            s=e[1]-e[3]
            m=(k%2,max(0,s),0,max(0,-s),*e[4:])
            out[m]=out.get(m,0)+(c if k<2 else -c)
        return self.ctx.from_dict({e:c for e,c in out.items() if c})

    def inv(self,f):
        return self.norm(super().inv(f))


def main():
    root,R,n,normal,cols,_,_,_,G=chart(None)
    names,graph,_,M,pivots,active,*_=load_normal(root)
    ring=ComplexLaurent(FREE)
    H,S=ring.v["ph"],ring.v["ps"]
    ja,jb,jc=map(ring.names.index,FREE)
    loc=[H,ring.norm(H*S),-H,-H*ring.v["is"],H*(2*S-4*S*S),ring.zero,ring.zero]

    def ev(f):
        return ring.norm(f.compose(*loc))

    loc[jc]=-ev(R)*ring.inv(ev(R.derivative(jc)))
    loc[jb]=-ev(G)*ring.inv(ev(G.derivative(jb)))
    loc=list(map(ring.norm,loc))
    assert not any(ev(f) for f in [R,*n])
    assert all(integral(f) for f in loc)
    print("exact base b",loc[jb],"c",loc[jc],flush=True)
    t=ring.v["e5_1"]
    b0=[ev(f.derivative(jb)) for f in n]
    c0=[ev(f.derivative(jc)) for f in n]
    nb=dict(zip(normal,b0))
    nc=dict(zip(normal,c0))
    nc["pg"]=ev(R.derivative(jc))
    X=list(map(ev,graph))
    direction=[ring.norm(nb.get(n,ring.zero)+t*nc.get(n,ring.zero)) for n in names]
    src,_,rows,*_=data()
    cn=[src.names().index(n) for n in normal]
    zeros=[ring.zero]*len(X)
    q=[]
    J=[]
    for i,f in enumerate(rows):
        J.append([evaluate_series(f.derivative(j),ring,X,zeros,0)[0] for j in cn])
        if i==32:
            q.append(ring.zero)
        else:
            r0,r1,r2=evaluate_series(f,ring,X,direction,2)
            assert not r0 and not r1
            q.append(r2)
    q=row_operations(q,J,pivots,ring)
    print("exact quadratic row terms",[len(q[i]) for i in active],flush=True)
    C=[[ev(M[i][l]) for l in cols]+[ring.norm(sum(
        (ev(M[i][l].derivative(jc))*b0[l] for l in cols),ring.zero))] for i in active]
    left=[[r[0],r[2],r[3]] for r in C]

    @lru_cache(maxsize=None)
    def d(indices):
        return det3([left[i] for i in indices],ring)

    selected=[tuple(active.index(i) for i in ids) for ids in [(8,24,27),(8,26,27),(8,24,26)]]
    assert any(d(ids) for ids in selected)
    aug=combinations(range(len(active)),4)

    def rationalize(f):
        exponents={e[0] for e in f.to_dict()}
        assert len(exponents)==1
        if exponents=={1}:
            f=ring.norm(-H*f)
        shift=f.degrees()[3]
        f=ring.norm(S**shift*f)
        assert integral(f)
        assert all(not any(e[i] for i in [0,2,3,4,6]) for e in f.to_dict())
        return str(f).replace("e5_1","tt")

    polys=[]
    for ids in sorted(aug):
        f=ring.norm(sum(((-1)**k*q[active[i]]*d(ids[:k]+ids[k+1:]) for k,i in enumerate(ids)),ring.zero))
        if f:
            polys.append(rationalize(f))
    print("exact projected polynomials",len(polys),flush=True)
    script="ring rr=0,(inv,tt,ps),lp;\nideal I="+",\n".join([*polys,"inv*ps*(ps+2)-1"])+";\n"
    script+='option(redSB); ideal J=std(I); print("exact boundary section"); print(vdim(J)); short=0; print(J);'
    ans=singular.run(script,timeout=120,script_path=SCRATCH/"i105_K0_boundary.sing",
                     log_path=SCRATCH/"i105_K0_boundary.singular.txt")
    print(ans.output,flush=True)
    if not ans.ok:
        raise SystemExit(ans.reason)


if __name__=="__main__":
    main()
