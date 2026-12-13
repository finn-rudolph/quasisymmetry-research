"""Free angular velocity in p^2+T^2=g k^2."""
from swarm.X87.boozer import AxisRing,Geometry,Sources
from jet import group,head
from zero_norm import coeff,sy,J
from flint import fmpq

def cone(mmax=3):
    r=AxisRing("T ki ni k nu x p g b b1 b2 b3 b4 b5 b6 b7 b8".split())
    e=r.g
    T,ki,ni,k,n,x,p,g,b,b1,b2=(e[t] for t in "T ki ni k nu x p g b b1 b2".split())
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni
    r.rules=[T*T+p*p-g*k*k,ki*k-1,ni*n-1]
    r.sigma=-ni*x
    r.tau=T+e["I2"]-n*ki**2
    a=p-x
    r.derivatives.update(k=k*(p-x),ki=ki*(x-p),x=x*x+n*n*(1-ki**4)+2*n*T*ki**2,
                         p=a*p-b*T,T=b*p+a*T,b=b1,**{f'b{i}':e[f'b{i+1}'] for i in range(1,8)})
    r.last_jets.append("b8")
    field=Geometry(r,Sources(r))
    field.first()
    rows={}
    for m in range(2,mmax+1):rows.update(field.level(m))
    if mmax>=3:
        C=rows['C32']
        rows['H']=r.red(rows["Q3"]+2*x*ni*(r.D(C)-2*p*C))
    if mmax>=3:
        Q=rows["Q2"]
        rows["C"]=r.red(rows["C32"]-k**2*ni*(r.D(r.D(Q))+x*r.D(Q)-5*(x*x+n*n)*Q)/8)
    assert 3*rows["Q2"].derivative(r.idx["b"])==-2*k**2*(1+4*g)*T-4*n*g
    return r,rows

def angular(r,F,u=1):
    # p normalized to 1, x approaches u, L=1-u
    w=dict(x=1,p=1,T=1,b=1,**{f'b{i}':i+1 for i in range(1,9)})
    k,n=sy.symbols("k n")
    env=dict(x=u,p=1,T=-J,b=-J,k=k,ki=1/k,nu=n,ni=1/n)
    for j in range(1,9):env[f'b{j}']=-J*sy.factorial(j)
    for name,f in F.items():
        z,h=head(r,f,**w)
        print("finite",name,z,len(h),coeff(r,h,env),flush=True)

def main(mmax=3):
    r,F=cone(mmax)
    print("3Q2",3*F["Q2"],flush=True)
    print([(k,len(f)) for k,f in F.items()])
    angular(r,F)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
