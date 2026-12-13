"""At k=0, x=J n h+s, V=Ds-s^2-n^2, L=k'/k.
The signed norm is G=V(1+(s+L)/(J n h)+V/(4 n^2 h^2)).
"""
from swarm.X87.boozer import AxisRing,Geometry,Sources
from jet import group
from flint import fmpq
from zero_norm import coeff,env0,J,n
import sympy as sp
def raw(mmax=3,N=10):
    r=AxisRing(["J","ki","ni","k","nu","s"]+[f"L{i}" for i in range(N+1)]+[f"V{i}" for i in range(N+1)])
    g=r.g
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni=tuple(g[t] for t in ("k","ki","nu","ni"))
    J,s,l,V=g["J"],g["s"],g["L0"],g["V0"]
    r.rules=[J**2+1,ki*k-1,ni*n-1]
    h=ki**2
    r.sigma=-ni*s-J*h
    r.tau=g["I2"]-J*(l+s)+k*k*V*ni/2
    r.derivatives.update(k=l*k,ki=-l*ki,s=s*s+n*n+V)
    for name in ["L","V"]:
        for i in range(N):r.derivatives[f'{name}{i}']=g[f'{name}{i+1}']
        r.last_jets.append(f'{name}{N}')
    geom=Geometry(r,Sources(r))
    geom.first()
    rows={}
    for m in range(2,mmax+1):rows.update(geom.level(m))
    if mmax>=3:rows["H"]=r.red(rows["Q3"]-2*r.sigma*(r.D(rows["C32"])-2*(J*n*h+s+l)*rows["C32"]))
    return r,rows

def weights(s,l,v,d):
    return dict(k=-1,ki=1,s=s,**{f"L{i}":l+i*d for i in range(11)},**{f"V{i}":v+i*d for i in range(11)})
def info(r,f):
    a=group(r,f,ki=1,k=-1)
    print([(i,len(v)) for i,v in a.items()],flush=True)
    top=a[max(a)]
    if len(top)<80:print(top,flush=True)
    for b in [0,1,2]:
        w=weights(b,b,2*b,b)
        t=group(r,f,**w)
        print("diagonal",b,max(t),len(t[max(t)]),flush=True)
        if b==1 and len(t[max(t)])<52:print(t[max(t)],flush=True)
def main(mmax=3):
    r,F=raw(mmax)
    for name,f in F.items():
        print(name,len(f),flush=True)
        info(r,f)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
