"""At k->0, use R=K L and V=Ds-s²-n² with free D-jets."""
from slow import group,coeff,env0,J,n,sp,AxisRing,Geometry,Sources,fmpq
from top_inf import load
from reduced import lift
def ring(N=10):
    r=AxisRing(["J","ki","ni","k","nu","s"]+[f"R{i}" for i in range(N+1)]+[f"V{i}" for i in range(N+1)])
    g=r.g
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni=tuple(g[t] for t in ("k","ki","nu","ni"))
    J,s,R,V=g["J"],g["s"],g["R0"],g["V0"]
    r.rules=[J**2+1,ki*k-1,ni*n-1]
    h=ki**2
    r.sigma=-ni*s-J*h
    r.tau=g["I2"]-J*(R*h+s)+k*k*V*ni/2
    r.derivatives.update(k=R*ki,ki=-R*ki**3,s=s*s+n*n+V)
    for name in ["R","V"]:
        for i in range(N):r.derivatives[f'{name}{i}']=g[f'{name}{i+1}']
        r.last_jets.append(f'{name}{N}')
    return r
def initial(num=0,src=None):
    a,F=load(num) if src is None else src
    r=ring()
    p=(r.g["J"]*r.nu+r.g["R0"])*r.ki**2+r.g["s"]
    T=r.tau-r.g["I2"]+r.nu*r.ki**2
    # x is not a generator here
    env=dict(r.g)
    env.update(pi=r.zero,x=-r.sigma*r.nu)
    for name,w in zip("PT",(p,T)):
        for j in range(13):
            env[f'{name}{j}']=w if j<=8 else r.zero
            if j<8:w=r.D(w)
    out={}
    for key,v in F.items():
        if key=='H':continue
        out[key]=r.red(v.compose(*[env[t] for t in a.names]))
        print(key,len(out[key]),flush=True)
    return r,out
def main(num=0,raw=0):
    if raw:
        r=ring()
        geom=Geometry(r,Sources(r))
        geom.first()
        F={}
        for m in range(2,num+1):
            F.update(geom.level(m))
            print('level',m,[(j,len(f)) for j,f in F.items()],flush=True)
    else:r,F=initial(num)
    for key,f in F.items():
        g=group(r,f,ki=1,k=-1)
        print(key,[(j,len(w)) for j,w in g.items()],flush=True)
        for j,w in list(g.items())[:6]:
            print(j,[(v,p) for v,p in zip(r.names,w.degrees()) if p],flush=True)
            if len(w)<65:print(coeff(r,w,env0()),flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
