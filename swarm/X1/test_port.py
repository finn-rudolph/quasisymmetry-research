"""Compare real-mode port to M7, and verify exact modular tower identities."""
import sys,time
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path('swarm/M7').resolve()))
from exact_tower import Tower,harms,dot,cross


def check_real(N,K,planar=False,infl=False):
    import jax.numpy as jnp
    from tpsa_tower import Tower as M7
    if infl:
        from tpsa_infl import InflTower as M7
    tw=Tower(N,K,0,planar,infl); old=M7(N,K,Nz=tw.nz,planar=planar)
    rng=np.random.default_rng(1); xf=np.zeros(tw.nfull)
    for nm,sl in tw.sl.items():
        L=sl.stop-sl.start
        xf[sl]=rng.normal(size=L)*(0.5**np.arange(L)*0.7 if L==K+1 else 0.5)
    xf[~tw.free]=0; xf[tw.sl['sig'].start]=1; xf[tw.sl['sig'].start+1]=0 if infl else .8
    if infl: xf[tw.sl['sig'].start+2]=.7
    xf[tw.sl['kap'].start]=1.1; xf[tw.sl['j1'].start]=.9
    ra,_,B=tw.residual(xf,parts=True)
    rb,groups,Bb=old.residual(jnp.array(xf[tw.ifree]),jnp.array(xf),parts=True)
    assert tw.groups==groups,(tw.groups,groups)
    diff=np.max(np.abs(ra-np.array(rb))); rel=diff/(1+np.max(np.abs(rb)))
    print('REAL',N,K,planar,infl,'groups',groups,'residual max diff',diff,'rel',rel,flush=True)
    assert rel<1e-8
    for n in range(1,N+1):
        for i in range(3):
            a,b=B['X'][n][i],Bb['X'][n][i]; v=min(a.v,b.v)
            diff=np.max(np.abs(a.c[:,:v+1]-np.array(b.c)[:,:v+1]))
            assert diff/(1+np.max(np.abs(b.c[:,:v+1])))<1e-8,(n,i,diff)
    # Directional derivative comparison against M7's independent JAX AD.
    import jax
    dx=rng.normal(size=tw.nfull)*tw.free
    _,d=tw.residual(xf,dx[:,None])
    _,db=jax.jvp(lambda x: old.residual(x,jnp.array(xf)),(jnp.array(xf[tw.ifree]),),(jnp.array(dx[tw.ifree]),))
    rel=np.max(np.abs(d[:,0]-np.array(db)))/(1+np.max(np.abs(db)))
    print('REAL derivative rel',rel,flush=True); assert rel<1e-8


def check_mod(N,K,p,planar=False,infl=False):
    tw=Tower(N,K,p,planar,infl); xf=tw.random(2); rr,_,B=tw.residual(xf,parts=True)
    r=tw.r; X,Xt,Xz=B['X'],B['Xt'],B['Xz']; count=0
    def zero(a,tag):
        nonlocal count
        if a.v<0:return
        assert np.all(a.c[:,:a.v+1]==0),(tag,a.v,np.count_nonzero(a.c[:,:a.v+1]))
        count+=a.c.shape[0]*(a.v+1)
    for n in range(2,N+2):
        zero(tw.project(tw.phi(n,X,Xt,Xz),[(n,'c'),(n,'s')]),f'Phi{n}top')
    for n in range(2,N+1):
        zero(B['info'][f'Jtop{n}'],f'J{n}top')
        E=sum(dot(Xt[a],Xt[n-a]) for a in range(n+1))
        if not infl: zero(tw.project(E,harms(n,kmin=1)),f'E{n}')
        G=sum(dot(Xt[a],Xz[n-a]) for a in range(n))
        zero(tw.project(G,harms(n,kmin=1)).ds(),f'G{n}')
        J=tw.jac(n,X,Xt,Xz)
        zero(J-(r.const(xf[tw.sl[f'j{n}'].start]) if n%2 else 0),f'J{n}')
        if n%2==0 and not infl:
            zero(tw.Qmean(n-1,X[:n+1],Xt[:n+1],{k:v for k,v in B['lam'].items() if k<=n},B['P'][n-1]),f'Q{n}')
    # Exact product rule / AD validation using degree-one dual input in an independent finite extension:
    # compare tangent-column combinations (linearity); values are independently geometry-checked above.
    rng=np.random.default_rng(9); D=rng.integers(0,p,size=(tw.nfull,2)).astype(float); D[~tw.free]=0
    _,ds=tw.residual(xf,D); _,dsum=tw.residual(xf,r.red(D[:,:1]+D[:,1:]))
    assert np.all(r.red(ds[:,0]+ds[:,1])==dsum[:,0])
    print('MOD',N,K,p,planar,infl,'geometry coefficients',count,'groups',tw.groups,'AD linearity PASS',flush=True)

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'mod'
    if mode=='real':
        for N,K,planar,infl in [(3,14,False,False),(4,18,False,False),(4,18,True,False),(4,20,False,True)]: check_real(N,K,planar,infl)
    else:
        for p in (65537,786433):
            for N,K,planar,infl in [(3,14,False,False),(4,18,False,False),(4,18,True,False),(5,22,True,False),(4,22,False,True)]: check_mod(N,K,p,planar,infl)
