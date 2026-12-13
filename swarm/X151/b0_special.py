from zero_norm import *
from swarm.X87.boozer import AxisRing,Geometry,Sources

def special(mmax=4,N=10):
    r=AxisRing(["J","ki","ni","k","nu","s"]+[f"R{i}" for i in range(N+1)]+[f"q{i}" for i in range(N+1)])
    g=r.g
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni=tuple(g[t] for t in ("k","ki","nu","ni"))
    J,s,U,q=g["J"],g["s"],g["R0"],g["q0"]
    r.rules=[J**2+1,ki*k-1,ni*n-1]
    h=ki**2
    r.sigma=-ni*s+J*h
    r.tau=J*(q-U)/2-n*h
    L=(U+q)/2-s+J*n*h
    r.derivatives.update(k=L*k,ki=-L*ki,s=s*s+n*n-2*J*n*h*U)
    for name in ["R","q"]:
        for i in range(N):r.derivatives[f'{name}{i}']=g[f'{name}{i+1}']
        r.last_jets.append(f'{name}{N}')
    geom=Geometry(r,Sources(r,constants={"I2":0,"b11":0,"b02":2*g["b20"]+g["pp"]/2}))
    geom.first()
    rows={}
    for m in range(2,mmax+1):rows.update(geom.level(m))
    return r,rows
def main(mmax=4):
    r,F=special(mmax)
    weights=dict(ki=1,k=-1,s=1,**{f'R{i}':1+2*i for i in range(11)},**{f'q{i}':-4+2*i for i in range(11)})
    env=env0()
    env["s"]=2*J*n*R
    P=J*n*R
    Q=-J/(84*n)
    for j in range(11):
        env[f'R{j}']=P
        env[f'q{j}']=Q
        P*=-(1+2*j)*J*n
        Q*=(4-2*j)*J*n
    for name,f in F.items():
        parts=group(r,f,**weights)
        h=parts[max(parts)]
        z=coeff(r,h,env)
        print(name,len(f),max(parts),len(h),z,flush=True)
        if name=="C42":assert max(parts)==9 and z==-72*R*n**5
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
