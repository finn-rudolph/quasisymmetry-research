"""Raw arclength jets. Wavelength chart using k^2-leading division of Q2."""
from swarm.X87.boozer import AxisRing,Geometry,Sources
from jet import group
from flint import fmpq
from functools import lru_cache

def raw(mmax=3,N=12):
    r=AxisRing(["ki","ni","pi","k","nu","x"]+[f"P{i}" for i in range(N+1)]+[f"T{i}" for i in range(N+1)])
    g=r.g
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni=tuple(g[t] for t in ("k","ki","nu","ni"))
    r.rules=[ki*k-1,ni*n-1]
    x,p,T=g["x"],g["P0"],g["T0"]
    r.rules.append(p*g["pi"]-1)
    r.derivatives["pi"]=-g["P1"]*g["pi"]**2
    h=ki**2
    r.sigma=-ni*x
    r.tau=g["I2"]+T-n*h
    r.derivatives.update(k=(p-x)*k,ki=(x-p)*ki,x=x*x+n*n*(1-h**2)+2*n*h*T)
    for s in "PT":
        for j in range(N):r.derivatives[f"{s}{j}"]=g[f"{s}{j+1}"]
        r.last_jets.append(f"{s}{N}")
    geom=Geometry(r,Sources(r))
    geom.first()
    rows={}
    for m in range(2,mmax+1):
        rows.update(geom.level(m))
    if mmax>=3:rows["H"]=r.red(rows["Q3"]-2*r.sigma*(r.D(rows["C32"])-2*p*rows["C32"]))
    # full unreduced Q2
    I,b20,b02,b11,pp,w,j,U,V=(g[s] for s in 'I2 b20 b02 b11 pp P1 P2 T1 T2'.split())
    G=p*p+T*T
    G1=2*(p*w+T*U)
    G2=2*(p*j+w*w+T*V+U*U)
    d=2-4*b20+2*b02-pp
    f=-1+2*b20-4*b02-pp
    q=(4*G2-(8*p+2*x)*G1-4*x*p*(G-I*I)
       +8*n*n*h*h*G+h*(n*n*d-12*n*T*G-8*n*I*G+4*n*(T*(I*I+w)-p*U)-12*n*b11*p)
       +k*k*(n*n*f+6*n*x*b11+d*x*x-6*x*p+2*w)
       +2*n*n*(G-I*I)-4*n*T*(1+d)+4*n*I+12*x*T*b11-2*pp)
    assert 3*rows["Q2"]==q,3*rows["Q2"]-q
    return r,rows

def prepare(r,rows,N):
    F=r.red(r.g["P1"]-fmpq(3,2)*r.ki**2*rows["Q2"])
    assert F.degrees()[r.idx['k']]<=0
    forms={}
    for i in range(1,N+1):
        top=group(r,F,k=1,ki=-1)[0]
        assert all(top.degrees()[r.idx[f"P{j}"]]<=0 for j in range(i,13))
        forms[i]=F
        if i<N:F=r.D(F)
    return forms

def deg_table(r,f):
    a={}
    for m,c in f.to_dict().items():
        k=m[r.idx["k"]]-m[r.idx["ki"]]
        p=m[r.idx["x"]]+sum((i+1)*m[r.idx[f"P{i}"]]+i*m[r.idx[f"T{i}"]] for i in range(13))
        t=sum(m[r.idx[f"T{i}"]] for i in range(13))
        a[(k,p,t)]=a.get((k,p,t),0)+1
    return a

def basic_reduce(r,f,forms,cut,verbosity=0):
    """Reduce to eliminate P1,... down to k power cut.
    Preserve exact validity of all lower powers in tail if needed.
    """
    for j in range(f.degrees()[r.idx['k']],cut-1,-2):
        for s in range(max(forms),0,-1):
            name=f"P{s}"
            parts=group(r,f,k=1,ki=-1)
            if j not in parts:continue
            at=parts[j]
            if at.degrees()[r.idx[name]]<=0:continue
            # replace one factor of the current jet in its positive terms
            f-=at
            while at.degrees()[r.idx[name]]>0:
                power=at.degrees()[r.idx[name]]
                den=r.g[name]
                coeff,empty=divmod(at,den)
                full=r.red(coeff*forms[s])
                delta=group(r,full,k=1,ki=-1)
                assert max(delta,default=j)<=j
                at=delta.pop(j,r.zero)+empty
                assert at.degrees()[r.idx[name]]<power
                f+=sum((q for w,q in delta.items() if w>=cut),r.zero)
            f+=at
        if verbosity:print("degree",j,len(group(r,f,k=1,ki=-1).get(j,[])),len(f),flush=True)
    return f

def main(mmax=3,cut=0):
    r,rows=raw(mmax=mmax)
    needs=max(i for i in range(1,13) if any(f.degrees()[r.idx[f'P{i}']]>0 for f in rows.values()))
    print("raw",[(k,len(f)) for k,f in rows.items()],"needs",needs,flush=True)
    forms=prepare(r,rows,needs)
    print("derivatives",[(i,len(v)) for i,v in forms.items()],flush=True)
    for name,f in rows.items():
        if name=="Q2":continue
        print(name,flush=True)
        f=basic_reduce(r,f,forms,cut,verbosity=1)
        for k,v in group(r,f,k=1,ki=-1).items():
            if k<cut:continue
            print("powers",name,k,deg_table(r,v),flush=True)
            if len(v)<72:print(v,flush=True)
if __name__=="__main__":
    import sys
    main(*map(int,sys.argv[1:]))
