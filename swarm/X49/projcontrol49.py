# Last updated 2026-11-27 14:31 by X49
"""F4 controls for P_7 and the vertical P_6 rank, using full kernel charts."""
from pathlib import Path
from flint import fmpq_mpoly_ctx
from qslib import msolve
from raw49 import NORMAL,P,load_raw
from lower49 import level
from scaled49 import load_partial


def test(C,G,level_min,rankS):
    F=load_partial(C,G,level_min)
    low=[n for n in G if 0<level(n)<level_min]
    normals=[n for n in NORMAL if n in low]
    cof=["g1"]+[n for n in low if n not in normals]
    if rankS:
        normals=["s"]+normals
    dn=[f"v{i}" for i in range(len(normals))]
    def run(variables,polys,tag):
        polynomials=[{tuple(m):int(c.p)*pow(int(c.q),-1,P)%P
                      for m,c in f.terms()} for f in polys if f]
        fn=Path(f"swarm/X49/scratch/projctrl_{level_min}_{tag}.ms")
        a=msolve.write_input(fn,polynomials,P,variables,keep_unused=True)
        res=msolve.run_msolve(fn,mode="g2",linalg=2,threads=4,timeout=35,max_rss_gb=2.5)
        print("control",level_min,tag,a.sha256,res.summary(),flush=True)
        if not res.answer.ok:
            raise SystemExit(3)
        assert res.answer.is_unit
    # Check both the linear face inclusion theorem and the full rank.
    vars_=tuple(cof)+tuple(dn)+("ig",)
    R=fmpq_mpoly_ctx.get(tuple(vars_))
    g=dict(zip(vars_,R.gens()))
    v=[g.get(n,R.constant(0)) for n in G]
    v[list(G).index("k3v0")]=-g["g1"]/12
    z=R.constant(0)
    Jacobian=[sum((f.derivative(n).compose(*v,ctx=R)*g[k] for n,k in zip(normals,dn)),z) for f in F]
    assert all(not f.compose(*v,ctx=R) for f in F)
    guard=g["ig"]*g["g1"]-1
    for i,n in enumerate(dn):
        run(vars_,Jacobian+[guard,g[n]-1],f"kernel{i}")
    # Force each proposed normal to be zero in the residue.
    vars_=tuple(low)+("g1","ig","inv")
    R=fmpq_mpoly_ctx.get(vars_)
    m=dict(zip(vars_,R.gens()))
    v=[m.get(n,R.constant(0)) for n in G]
    face=[f.compose(*v,ctx=R) for f in F]
    guard=[m["ig"]*m["g1"]-1]
    if level_min==6:
        guard+=[m["k3v3"]]
    for n in (n for n in NORMAL if n in low):
        q=m[n]+m["g1"]/12 if n=="k3v0" else m[n]
        run(vars_,face+guard+[m["inv"]*q-1],f"face_{n}")


if __name__=="__main__":
    C,G,_=load_raw()
    for lev,s in ((7,True),(6,False)):
        test(C,G,lev,s)
