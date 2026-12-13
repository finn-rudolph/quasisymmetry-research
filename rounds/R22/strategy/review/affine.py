"""Level-6 obstruction on an arbitrary affine stationary-slope orbit.
This first derives the rows over Q, then uses a checked exact product in Singular.
No angular gauge directions in the strengths are removed.
"""
from rows import Disk,strength
from flint import fmpq_mpoly_ctx
from qslib import singular

def reduce_system(s,fixed,N=5):
    r=Disk("J m")
    J,m=r.get("J m")
    k,L,n=r.k,r.L,r.n
    r.rules.insert(0,J*J+1)
    if fixed: m=r.one
    v=J*(m*L**2-s)
    r.d.update(k=r.red(k*v*n),L=-L*v*n)
    r.sigma=J*(L**2-s)
    r.tau=r.g["I2"]-n*m*L**2
    # Freely reparametrize the odd strengths by factors J.
    profile={a:r.one for a in r.p}
    for group in strength.values():
        for a in group[1::2]: profile[a]=J
    subs={}
    def im(p):
        return r.sub(p,**subs)
    def divide(f):
        # Only on the branch m!=1.
        if fixed or not f: return f
        while True:
            g,rem=divmod(f,m-1)
            if rem: return f
            f=g
    equations={}
    pivots=[]
    print("sign",s,"m=1" if fixed else "m!=1",flush=True)
    for degree in range(2,N+1):
        r.p={a:t*subs.get(a,r.g[a]) for a,t in profile.items()}
        rows=r.compute(degree)
        # Only add rows for this level. Keep previously unsolved constraints.
        for name,f in rows.items():
            if int(name[1])!=degree: continue
            for i in sorted({e[r.idx["k"]]-e[r.idx["L"]] for e in f.to_dict()}):
                g=r.coeff(f,k=max(i,0),L=max(0,-i))
                assert i%2==0
                if g.degrees()[0]>0:
                    assert not g.subs({"J":0})
                    g=r.red(-J*g)
                assert g.degrees()[0]<=0
                equations[name,i]=divide(g)
        while True:
            choices=[]
            for nm,p in equations.items():
                for var in ("b02 b20 pp j2 I4 c30 c12 c03 e31 e40 e22 e04 pp2 e13 "
                            "g41 g50 g32 j4 g14 I6 g05 b11").split():
                    a=r.diff(p,var)
                    if len(a)!=1: continue
                    mon,val=next(iter(a.to_dict().items()))
                    ih,iz=mon[r.idx["h"]],mon[r.idx["n"]]
                    if sum(mon)!=ih+iz: continue
                    inv=n**ih*r.h**iz/val
                    assert r.red(inv*a)==1
                    choices.append((len(p),nm,var,inv))
            if not choices: break
            _,nm,var,inv=min(choices,key=lambda z:z[0])
            sol=r.red(r.g[var]-equations[nm]*inv)
            assert sol.degrees()[r.idx[var]]<=0 and var not in subs
            assert not r.sub(equations[nm],**{var:sol})
            pivots.append((nm,var))
            subs={a:r.sub(p,**{var:sol}) for a,p in subs.items()}
            subs[var]=sol
            equations={nm:divide(q) for nm,p in equations.items() if (q:=im(p))}
        print("level",degree+1,"pivots",len(pivots),"constraints",len(equations),
              "terms",sum(map(len,equations.values())),flush=True)
    print("solved",pivots,flush=True)
    return r,equations

def product(r,eq):
    # Clear only powers of nonzero n, using n*h=1. Keep a new inverse iN.
    ids=[s for s in r.names if s not in ("h","n") and any(f.degrees()[r.idx[s]]>0 for f in eq.values())]
    names=["iN","n"]+ids
    ctx=fmpq_mpoly_ctx.get(names)
    gen=ctx.gens()
    polys=[]
    for label,f in sorted(eq.items(),key=lambda x:len(x[1])):
        dic=f.to_dict()
        w=lambda t:t[r.idx["n"]]-t[r.idx["h"]]
        cut=min(w(t) for t in dic)
        data={(0,w(t)-cut)+tuple(t[r.idx[s]] for s in ids):c for t,c in dic.items()}
        assert len(data)==len(dic)
        poly=ctx.from_dict(data)
        assert poly
        polys.append(poly)
    polys.append(gen[0]*gen[1]-1)
    script=singular.ring(0,names)+singular.ideal(polys,names)
    script+='\noption(redSB); ideal G=std(I);\n'+singular.emit("unit","size(G)==1 && G[1]==1")
    script+='\nif (size(G)==1 && G[1]==1){ matrix U=lift(I,ideal(1)); matrix W=matrix(I)*U;\n'
    script+=singular.emit("cert","W[1,1]")+'\n}\n'
    print("checking rational product",names,len(polys),flush=True)
    run=singular.run(script,timeout=60,max_rss_gb=1.2,cores="0-3")
    if not run.ok: raise RuntimeError(run.summary())
    print("unit",run.value("unit"),"input",run.script_sha256,flush=True)
    assert run.value("unit")=="1" and run.value("cert")=="1"
    print("rational product 1 verified",flush=True)

if __name__=="__main__":
    for s in (1,-1):
        for f in (True,False):
            product(*reduce_system(s,f))
    print("All affine stationary cases excluded. PASS")
