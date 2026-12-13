from transfer import *
from math import factorial

def terms(s,f,k):
    J,n,X,U,V,m=s.get('J n X U V m')
    wt=weights(1,1,0)
    for i in range(10):wt['Q'+str(i)]=i-1
    t=group(s,f,wt)
    b=max(t)
    z=t[b]
    base=dict(X=s.one,pp=2*s.g['b02']-4*s.g['b20']-1,a=-4*J*n,b11=J*(s.k**2/4-s.g['I2']**2)/3)
    for i in range(10):
        base['P'+str(i)]=s.one*factorial(i)
        base['Q'+str(i)]=s.z
    ev=lambda f:s.sub(f,**base)
    assert not ev(z)
    u=ev(s.diff(z,'k')*s.k-s.diff(z,'L')*s.L)/2
    v=s.z
    A=-m/2;B=s.one
    for i in range(10):
        u+=A*ev(s.diff(z,'P'+str(i)))
        v+=B*ev(s.diff(z,'Q'+str(i)))
        A*=1+i-m
        B*=-1+i-m
    sub=ev(t[b-1]+J*n*s.L**2*(s.diff(z,'X')+s.diff(z,'P0'))+s.g['b']*n*s.diff(z,'a'))
    assert b==dict(Q=2,C=3,M=4,N=5,A=6,B=8)[k]
    return u,v,sub


def go(s,ff):
    g={k:terms(s,v,k) for k,v in ff.items()}
    from itertools import combinations
    for i,j in combinations('QCMNAB',2):
        p=s.red(g[i][0]*g[j][1]-g[j][0]*g[i][1])
        if i+j=='QC':print(i+j,p.factor())
        if i+j=='CM':
            z=s.sub(p,m=s.one/2)
            print('CM determinant at 1/2',z)
            assert z
    for i,j,k in combinations('QCMNAB',3):
        if i+j!='QC' or k not in 'MN':continue
        def row(k):
            u,v,z=g[k]
            return s.sub(u,m=s.one),s.sub(v,m=s.one),z
        a,b,c=row(i);d,e,f=row(j);p,q,r0=row(k)
        t=s.red(a*(e*r0-f*q)-b*(d*r0-f*p)+c*(d*q-e*p))
        print(i+j+k,t.factor(),flush=True)

