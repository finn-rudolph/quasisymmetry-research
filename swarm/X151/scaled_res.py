import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X87"))
from scaled import ring,solve_speed,ScaledGeometry,coeff,orders
from jet import group
from zero_norm import coeff as eval0,sy
from flint import fmpq

def get(cap=2,maxm=5):
    r=ring(cap)
    e=r.g
    f=solve_speed(r,cap)
    geo=ScaledGeometry(r,e["l0"],e["I2"]+r.nu*e["z0"])
    F={}
    for j in range(2,maxm+1):
        F.update(geo.level(j))
    assert not F.pop("Q2")
    return r,F

def show(cap=2,maxm=5,c=0):
    r,F=get(cap,maxm)
    v=sy.Symbol("v")
    t=sy.Symbol("t")
    d=sy.Symbol("d")
    env=dict(x=1,l0=v,z0=t,pp=2-4*sy.Symbol("b20")+2*sy.Symbol("b02")-d)
    z=t
    for j in range(1,14):
        z=z*(c*v+(j-1))
        env["z"+str(j)]=z
    for name,f in F.items():
        for i in orders(r,f):
            p=coeff(r,f,i)
            tab=group(r,p,x=1,l0=1,**{f'z{j}':j+c for j in range(14)})
            print(name,"order",i,len(p),"weights",[(j,len(z)) for j,z in tab.items()],flush=True)
            top=tab[max(tab)]
            val=eval0(r,top,env)
            print("top",sy.factor(val.subs(d,4+4*v)),flush=True)
if __name__=='__main__':show(*map(int,sys.argv[1:]))
