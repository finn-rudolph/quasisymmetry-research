"""The flat metric equations, all earlier oscillator pairs and both phases."""
import traceback
import sys
from swarm.X312.metricd import verify
from swarm.X87.boozer import AxisRing, Sources, series
from swarm.X161.rows import build


def make():
    waves=[(1,1,'a','b'),(2,2,'c','d'),(3,1,'a3','b3'),(3,3,'c3','d3')]
    names=["ki","ni","k","nu","x"]+[s+str(j) for s in "PT" for j in range(10)]
    names += [y for _,_,a,b in waves for y in (a,b)]
    r=AxisRing(names)
    g=r.g
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni=tuple(g[j] for j in ("k","ki","nu","ni"))
    r.rules=[k*ki-1,n*ni-1]
    x,p,T=g["x"],g["P0"],g["T0"]
    r.sigma=-x*ni
    r.tau=g["I2"]+T-n*ki**2
    r.derivatives.update(k=(p-x)*k,ki=(x-p)*ki,x=x*x+n*n*(1-ki**4)+2*n*ki**2*T)
    for s in "PT":
        for j in range(9):
            r.derivatives[s+str(j)]=g[s+str(j+1)]
        r.last_jets.append(s+"9")
    r.check_geometry(g["I2"])
    src=Sources(r,{"j2":r.zero,"j4":r.zero,"c03":r.zero})
    for j,m,a,b in waves:
        U,V=r.one,r.zero
        for _ in range(m):
            U,V=r.u*U-r.v*V,r.u*V+r.v*U
        r.derivatives[a]=-m*n*g[b]
        r.derivatives[b]=m*n*g[a]
        f=r.q**((j-m)//2)*(U*g[a]+V*g[b])
        assert r.D(f)+n*r.angle(f)==0
        src.beta[j]+=f
    src.betaS={i:series(r,src.S,src.beta,i) for i in range(5)}
    return r,src


def run():
    r,src=make()
    a,old=build()
    # Target is from a different implementation of the displacement recursion.
    env=dict(r.g,L=r.ki,h=r.ni,n=r.nu,X=r.g["x"],x=r.zero,y=r.zero)
    t={}
    for name,q in old.items():
        assert all(i<=0 or n in env for n,i in zip(a.names,q.degrees()))
        assert all(q.degrees()[a.idx[b]]<=0 for b in ["x","y","c03","j2","j4"])
        t[name]=r.red(q.compose(*(env.get(n,r.zero) for n in a.names)))
    print("All pairs",[(k,len(v)) for k,v in t.items()])
    verify(r,src,t,{})


if __name__=="__main__":
    try:
        run()
    except Exception:
        traceback.print_exc()
        print("FAIL. Definite metric test with waves unfinished.")
        sys.exit(3)
