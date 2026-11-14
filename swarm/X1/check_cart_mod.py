"""Independent exact Cartesian recomputation, with integrated Frenet/v frame."""
import numpy as np
from exact_tower import Tower,Series,harms,dot,cross


def check(N,K,p,planar,infl):
    tw=Tower(N,K,p,planar,infl); xf=tw.random(17); _,_,B=tw.residual(xf,parts=True); r=tw.r
    sk=(B['sig']*B['kap']).c[0];st=(B['sig']*B['tau']).c[0]
    fr=np.zeros((3,3,K+1));fr[:,:,0]=np.eye(3)
    # fr[frame index, Cartesian component, Taylor degree]
    for j in range(K):
        inv=r.invscalar(j+1)
        for c in range(3):
            t=r.red(np.sum(sk[:j+1]*fr[1,c,j::-1]))
            n=r.red(np.sum(-sk[:j+1]*fr[0,c,j::-1]+st[:j+1]*fr[2,c,j::-1]))
            b=r.red(np.sum(-st[:j+1]*fr[1,c,j::-1]))
            fr[:,c,j+1]=r.red(np.array([t,n,b])*inv)
    F=[[Series(r,fr[i,c][None,:]) for c in range(3)] for i in range(3)]
    count=0
    def zero(a,tag):
        nonlocal count
        if a.v<0:return
        assert np.all(a.c[:,:a.v+1]==0),(tag,a.v,np.count_nonzero(a.c[:,:a.v+1]))
        count+=a.c.shape[0]*(a.v+1)
    for a in range(3):
        for b in range(a,3):zero(dot(F[a],F[b])-(1 if a==b else 0),f'frame{a}{b}')
    X=[None]+[[sum(F[j][c]*B['X'][n][j] for j in range(3)) for c in range(3)] for n in range(1,N+1)]
    Xt=[[(B['sig']*F[0][c]).zmul(np.ones(tw.nz)) for c in range(3)]]+[[a.ds() for a in X[n]] for n in range(1,N+1)]
    Xz=[None]+[tw.vdz(X[n]) for n in range(1,N+1)]
    pts={tag:c for tag,c,_ in tw.pts}
    if infl:
        sig=B['sig'];nu=Series(r,xf[tw.sl['kap']][None,:]);sp=sig.ds()
        wc=np.zeros_like(sp.c);wc[:,:-1]=sp.c[:,1:];w=Series(r,wc,sp.v-1)
        pref=2*nu*w/sig
    for n in range(1,N+1):
        h=harms(n,kmin=1)
        E=tw.select(sum(dot(Xt[a],Xt[n-a]) for a in range(n+1)),h)
        if infl and n>=2:
            correction=sum(r.const(v).zmul(tw.bases[hh]) for v,hh in zip(pts[f'a{n}'],h))
            E=E+pref*correction
        zero(E,f'E{n}')
        G=sum(dot(Xt[a],Xz[n-a]) for a in range(n))
        zero(tw.select(G,h).ds(),f'g_thz{n}')
        J=tw.jac(n,X,Xt,Xz)
        jn=xf[tw.sl[f'j{n}'].start] if n%2 else 0
        zero(J-jn,f'Jac{n}')
        if n>=2:
            Gr=sum(a*dot(X[a],Xt[n-a]) for a in range(1,n+1))
            P=tw.phi(n,B['X'],B['Xt'],B['Xz'])
            zero(tw.dz(Gr).ds()-tw.select(P,h).ds(),f'd{n-1}')
        if n%2==0:
            Q=tw.Qmean(n-1,X,Xt,{k:v for k,v in B['lam'].items() if k<=n},B['P'][n-1])
            if infl:Q=Q-n*pref*r.const(pts[f'e{n-1}'][0])
            zero(Q,f'Q{n-1}')
    print('CARTESIAN EXACT PASS',dict(N=N,K=K,p=p,planar=planar,infl=infl,coefficients=count),flush=True)

if __name__=='__main__':
    for p in (65537,786433):
        for N,K,pl,inf in [(4,22,False,False),(5,24,True,False),(4,26,False,True)]:check(N,K,p,pl,inf)
