"""Signed derivatives q=p-JT, s=x-J n/k^2, J^2=-1."""
from swarm.X87.boozer import AxisRing,Geometry,Sources
from jet import group
from flint import fmpq
import sympy as sp

def raw(mmax=3,N=10):
    r=AxisRing(["J","ki","ni","k","nu","s"]+[f"P{i}" for i in range(N+1)]+[f"q{i}" for i in range(N+1)])
    g=r.g
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni=tuple(g[t] for t in ("k","ki","nu","ni"))
    J,s,p,q=g["J"],g["s"],g["P0"],g["q0"]
    r.rules=[J**2+1,ki*k-1,ni*n-1]
    h=ki**2
    r.sigma=-ni*s-J*h
    r.tau=g["I2"]+J*(q-p)-n*h
    l=p-s-J*n*h
    r.derivatives.update(k=l*k,ki=-l*ki,s=s*s+n*n+2*J*n*h*q)
    for name in ["P","q"]:
        for i in range(N):r.derivatives[f'{name}{i}']=g[f'{name}{i+1}']
        r.last_jets.append(f'{name}{N}')
    geom=Geometry(r,Sources(r))
    geom.first()
    rows={}
    for m in range(2,mmax+1):rows.update(geom.level(m))
    if mmax>=3:rows["H"]=r.red(rows["Q3"]-2*r.sigma*(r.D(rows["C32"])-2*p*rows["C32"]))
    return r,rows
def weights(s=2,p=2,q=2,d=2):
    return dict(ki=1,k=-1,s=s,**{f'P{i}':p+i*d for i in range(11)},**{f'q{i}':q+i*d for i in range(11)})
def split(r,f):
    z=group(r,f,**{f'q{i}':1 for i in range(11)})
    return z.get(0,r.zero),z.get(1,r.zero),sum((x for a,x in z.items() if a>1),r.zero)
def info(r,f):
    z,v,u=split(r,f)
    for q in (z,v,u):
        g=group(r,q,**weights())
        print("weights",[(a,len(v)) for a,v in g.items()],flush=True)
    a=group(r,z,**weights())
    print('top independent',a[max(a)] if a and len(a[max(a)])<80 else '...',flush=True)
def main(mmax=3):
    r,rows=raw(mmax)
    for name,f in rows.items():
        print(name,len(f),flush=True)
        info(r,f)
if __name__=="__main__":
    import sys
    main(*map(int,sys.argv[1:]))
