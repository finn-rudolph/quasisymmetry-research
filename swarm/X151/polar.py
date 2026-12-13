"""Projective jet test on G = p^2 + T^2 nonzero.
Use p'=a p-b T, T'=b p+a T. S3,S4 etc refer to X28 rows.
"""
from swarm.X87.boozer import AxisRing, Geometry, Sources
from jet import group, head
from flint import fmpq

def polar():
    r=AxisRing("T gi ki ni G k nu x p a u1 b b1 b2 b3 b4 b5 b6".split())
    g=r.g
    T,gi,ki,ni,G,k,n,x,p,a,u,b,b1,b2=(g[s] for s in "T gi ki ni G k nu x p a u1 b b1 b2".split())
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni
    r.rules=[T*T+p*p-G,gi*G-1,ki*k-1,ni*n-1]
    r.sigma=-ni*x
    r.tau=T+g["I2"]-n*ki**2
    r.derivatives.update(k=k*(p-x),ki=ki*(x-p),G=2*a*G,gi=-2*a*gi,
                         x=x*x+n*n*(1-ki**4)+2*n*T*ki**2,p=a*p-b*T,T=b*p+a*T,a=u,b=b1,
                         **{f'b{i}':g[f'b{i+1}'] for i in range(1,6)})
    r.last_jets.extend(["b6","u1"])
    return r

weights=dict(T=1,gi=-2,G=2,x=1,p=1,a=1,u1=2,b=1,**{f'b{i}':i+1 for i in range(1,7)})

def derive(solve=True):
    r=polar()
    g=r.g
    G,gi,n,ni,x,T,p=(g[s] for s in "G gi nu ni x T p".split())
    field=Geometry(r,Sources(r))
    field.first()
    Q2=field.level(2)['Q2']
    assert Q2.derivative(r.idx["u1"])==G*fmpq(8,3)
    r.last_jets.remove("u1")
    r.derivatives['a']=r.red(g['u1']-gi*Q2*fmpq(3,8))
    assert r.derivatives['a'].degrees()[r.idx['u1']]<=0
    field=Geometry(r,Sources(r))
    assert field.level(2)['Q2']==0
    rows=field.level(3)
    C=rows["C32"]
    H=r.red(rows["Q3"]+2*x*ni*(r.D(C)-2*p*C))
    print("b2",C.derivative(r.idx["b2"]),H.derivative(r.idx["b2"]),flush=True)
    print("b3",C.derivative(r.idx["b3"]),H.derivative(r.idx["b3"]),flush=True)
    if solve:
        coeff=C.derivative(r.idx["b2"])
        assert coeff==G or coeff==-G
        F=r.red(g["b2"]-(gi if coeff==G else -gi)*C)
        assert all(F.degrees()[r.idx[f"b{i}"]]<=0 for i in range(2,7))
        r.derivatives["b1"]=F
        subst={**g,"b2":F}
        out=r.red(H.compose(*[subst[s] for s in r.names]))
        assert all(out.degrees()[r.idx[f"b{i}"]]<=0 for i in range(2,7))
        return r,{"A":r.derivatives["a"],"B":F,"R":out,"C":C,"H":H}
    return r,dict(Q=Q2,C=C,H=H)

def main():
    r,fs=derive()
    for name,val in fs.items():
        parts=group(r,val,**weights)
        print(name,[(w,len(z)) for w,z in parts.items()],flush=True)
        print(next(iter(parts.values())),flush=True)
if __name__=='__main__':main()
