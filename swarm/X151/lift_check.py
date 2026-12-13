"""Compare the constant Frenet variation to the unsolved E1--E5 rows.
Check the harmonic right-inverse construction in exact arithmetic.
"""
from swarm.X87.boozer import AxisRing,Geometry,Sources,STRENGTH
from flint import fmpq

def matrix(r,m):
    g=r.g
    n,k,s,L=r.nu,r.k,r.sigma,r.ki
    b=s*k
    u,v=r.u,r.v
    du=lambda p:p.derivative(r.idx['u'])
    dv=lambda p:p.derivative(r.idx['v'])
    h=sum(g[f'h{j}']*u**(m+1-j)*v**j for j in range(m+2))
    strength=-dv(h)
    x=L*strength
    y=r.red(b*strength+k*du(h))
    base={'I2':r.red(r.tau+n*(k*k*(1+s*s)+L*L)/2)}
    var=dict(base)
    for j,key in enumerate(STRENGTH[m]):
        var[key]=g[key]+r.coeff(strength,m-j,j)
    if m%2:
        curr='I'+str(m+1)
        shear='j'+str(m-1)
        var[curr]=g[curr]+g['dc']
        var[shear]=g[shear]+g['ds']
    # The lower shape contributions that depend on a variation at this level
    # use only V1. All lower coefficients in the scalar profiles stay free.
    p=Geometry(r,Sources(r,base))
    q=Geometry(r,Sources(r,var))
    p.first()
    q.first()
    X,Y,Z=q.shape(m,p)
    assert not Z and X==x and Y==y-y.subs(dict(v=0))
    q.V[m]=(x,y,r.zero)
    for key,j in [('E1',m),('E3',m),('E4',m-1)]:assert getattr(p,key)(j)==getattr(q,key)(j)
    N=m+1
    d=r.red(q.E2(N)-p.E2(N)-r.angle(q.E1(N)-p.E1(N))/N)
    y0,rem=divmod(d,r.q)
    assert not rem
    A,B,D=r.red(L*L+b*b),b*k,k*k
    def lap(f):return r.red(D*du(du(f))-2*B*du(dv(f))+A*dv(dv(f)))
    rhs=n*lap(r.angle(h))/N
    if m%2:
        ell=(m-1)//2
        shear=(A+D)*r.q**ell+2*ell*r.q**(ell-1)*(A*v*v-2*B*u*v+D*u*u)
        rhs+=g['ds']*shear/N-g['dc']*r.q**ell
    assert not r.red(y0-rhs),(m,len(y0-rhs))
    print('shape and terminal identity',m,'terms',len(y0),flush=True)
    # Kernel shape h=u^(m+1) varies only Y. Its c1 entry is nonzero.
    assert r.coeff(y0,m-2,1).derivative(r.idx['h0'])==-n*k*k*m*(m-1)
    # Isotropic mean and dimensions checked from the actual coefficient matrix.
    if m%2:
        mean=r.mean(y0.subs(dict(k=1,L=1,s=0)),m-1)
        assert mean==g['ds']-g['dc']
        print('isotropic mean',m,mean,flush=True)
def harmonic(r):
    # Work with a pair of real polynomials for the complex harmonic.
    g=r.g
    L,k,s=r.ki,r.k,r.sigma
    u,v=r.u,r.v
    b=k*s
    A,B,D=L*L+b*b,b*k,k*k
    x,y=L*u,b*u+k*v
    h,j=r.one,r.zero
    re,im=L*L-b*b-k*k,2*L*b
    e,f=r.one,r.zero
    for d in range(1,15):
        h,j=r.red(x*h-y*j),r.red(x*j+y*h)
        for p in (h,j):
            du,dv=p.derivative(r.idx['u']),p.derivative(r.idx['v'])
            assert not r.red(D*du.derivative(r.idx['u'])-2*B*du.derivative(r.idx['v'])+A*dv.derivative(r.idx['v']))
        if not d%2:
            e,f=r.red(re*e-im*f),r.red(re*f+im*e)
            from math import comb
            alpha=fmpq(comb(d,d//2),2**d)
            assert r.mean(h,d)==alpha*e and r.mean(j,d)==alpha*f
    print('harmonic and angular mean check to degree 14',flush=True)
def main():
    r=AxisRing(['L','ni','k','n','s','tau','dc','ds']+[f'h{i}' for i in range(7)])
    r.ki,r.ni,r.k,r.nu,r.sigma,r.tau=(r.g[key] for key in ('L','ni','k','n','s','tau'))
    r.rules=[r.ki*r.k-1,r.ni*r.nu-1]
    for j in range(2,6):matrix(r,j)
    harmonic(r)
    print("CONSTANT_LIFT_CHECK_PASS",flush=True)
if __name__=='__main__':main()
