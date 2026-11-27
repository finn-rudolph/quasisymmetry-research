# Last updated 2026-11-27 15:08 by X51
"""Order-two compatibility on A2's d=3/8 vertical graph."""
import pickle
from itertools import combinations

from flint import nmod_mpoly_ctx, nmod_poly
from a_face import face, NORMAL
from a_f2 import det, LANE
from a_residue import P
from i105_v3_tangent import LocalRing
from i105_vertical_exact import VERTICAL_FREE
from qslib import msolve


def geometry():
    q,rows=face()
    old=LocalRing(("ph","ps",*VERTICAL_FREE[3]))
    path=LANE.parent/"X48/scratch/v3_normalized.pkl"
    with path.open("rb") as source:
        names,nums=pickle.load(source)
    vec={n:old.ctx.from_dict(f) for n,f in zip(names,nums)}
    assert not vec["pg"]
    r=LocalRing(("ph","ps","e3_1","e4_2","pole"))
    h,s,b,e42,z,iss=r.ctx.gens()
    e53=(b+h/2+s)/16
    e64=3*(e42+13*h/12-2*s/3)/16+e53
    h0,s0,f53,E83,f64,si=old.ctx.gens()
    z_at_e83_zero=(-h0*s0**2/28-16*h0*s0*f53+16*s0**2*f53/7
       -32*h0*s0*f64+32*s0**2*f64/7+12*h0*f53*si/7+24*h0*f64*si/7
       +5449*h0/2688-61*s0/21-115*f53/21+250*f64/21+3*si/448)
    e83=7*(z-r.norm(z_at_e83_zero.compose(h,s,e53,r.zero,e64,iss)))/8
    xold=[h,s,e53,e83,e64,iss]
    v=[r.norm(vec[n].compose(*xold)) for n in NORMAL[:-1]]
    degrees=[f.degrees()[-2] if f else 0 for f in v]
    print("low tangent z degrees",degrees,flush=True)
    pole_order=max(0,*degrees)
    v=[r.norm(r.ctx.from_dict({e[:-2]+(0,e[-1]):c
                             for e,c in f.to_dict().items() if e[-2]==pole_order}))
       for f in v]+[r.zero,r.ctx.constant(int(pole_order==0))]
    indexes=[q.names.index(n) for n in NORMAL]
    x0=[h,s,-4*h,iss,b,-s/2,r.ctx.constant(3)/8,e42,h*s/2+3*r.ctx.constant(1)/8,r.zero]
    def evaluate(f):
        return r.norm(f.compose(*x0))

    def derivative(f,j):
        return f.derivative(indexes[j]) if j<4 else f.derivative(0)-q.v["ih"]**2*f.derivative(2)

    M=[]
    for name,f in rows.items():
        assert not evaluate(f),name
        first=[derivative(f,j) for j in range(5)]
        a=[evaluate(x) for x in first]
        assert not r.norm(sum(g*w for g,w in zip(v,a))),name
        coef=r.norm(sum(evaluate(derivative(first[i],j))*v[i]*v[j]/(2 if i==j else 1)
                         for i in range(5) for j in range(i,5) if v[i] and v[j]))
        M.append(a+[coef])
    print("exact boundary and tangent verified over Q[H]/(4H^2+1)",len(M),"rows",flush=True)
    return r,M,pole_order


def tests(r,M,pole_order,h):
    ctx=nmod_mpoly_ctx.get(["ps","e3_1","e4_2","is"],P,"degrevlex")
    s,b,e42,iss=ctx.gens()
    h_value=ctx.constant(h)
    image=[h_value,s,b,e42,ctx.constant(0),iss]
    src=nmod_mpoly_ctx.get(r.names,P,"degrevlex")
    def red(f):
        return src.from_dict({e:int(c.p)*pow(int(c.q),-1,P)%P for e,c in f.to_dict().items()}).compose(*image)
    N=[[red(f) for f in row] for row in M]
    N=sorted([row for row in N if any(row)],key=lambda row:sum(map(len,row)))
    fs={}
    columns=[(0,1,2,3,5)] if not pole_order else [tuple(j for j in range(6) if j!=i) for i in (0,1,2)]
    for ii in columns:
        for rows in combinations(N[:13],5):
            f=det([[a[j] for j in ii] for a in rows])
            if not f:
                continue
            residual={}
            exponents=[e[0]-e[-1] for e in f.monoms()]
            low=min(exponents)
            for (k,l,m,j),c in f.to_dict().items():
                e=(k-j-low,l,m,0)
                residual[e]=(residual.get(e,0)+c)%P
            f=ctx.from_dict({e:c for e,c in residual.items() if c})
            if f:
                f*=pow(int(f.leading_coefficient()),-1,P)
                fs[str(f)]=f
    print("h root",h,"minors",len(fs),flush=True)
    if not fs:
        print("quadratic minors vanish identically on tested rows",flush=True)
        return
    path=LANE/"scratch"/f"V3_quad_{h}.ms"
    w=msolve.write_input(path,list(fs.values()),P,["ps","e3_1","e4_2"],guards=[s])
    print("input",w.sha256,flush=True)
    run=msolve.run_msolve(path,mode="g2",linalg=2,timeout=80,threads=4)
    print(run.summary(),flush=True)
    if not run.answer.ok:
        raise SystemExit(3)
    print("vdim",run.answer.vdim(),flush=True)


if __name__=="__main__":
    geometry_data=geometry()
    for root,_ in nmod_poly([1,0,4],P).roots():
        tests(*geometry_data,int(root))
