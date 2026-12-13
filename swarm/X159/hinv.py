"""Reciprocal transported sine. At m=c=1/z=0 use f via z, direct cubic via K."""
from hfront import *

def reciprocal():
    q=build(withN=False)
    g=q.g
    j,u,v,a,b,s,y,m,c,K,f,n,ni=[g[k] for k in 'J u v a b s y m c K z n ni'.split()]
    F=q.FF
    F['s']-=f/2
    F['z']=(-2*a-3)*f
    F['K']=(-2*a-5)*K
    q.field=F
    N=Nlift(q)
    q.r=q.R.subs(dict(K=0))+f*(-8*v-2*b)
    q.h=N+f*(-64*v+112*u*v-32*(a*v+b*u))/15
    q.R0=(a-2*u)*u-b*v
    q.N0=q.h+K-2*(q.D(q.r,F)-(4*u-5-2*a)*q.r)/15
    return q
def check(q):
    g=q.g
    for k in ('R0','N0'):
        h=getattr(q,k)
        print(k,len(h),'u=v=0',h.subs(dict(u=0,v=0)))
    L=linear(q,point(q),show=False)
    print(q.vars)
    print('field',L[:-2,:])
    print('linear rows',L[-2:,:])
    B,S=g['b'],g['s']
    f,y,a,d=g['z'],g['y'],g['a'],g['d']
    a0=d*y/12
    print('res on H2',q.map(q.N0,u=q.zero,v=q.zero,a=a0,b=g['J']*a0,s=-g['J']*a0*(1+2*a0),K=q.zero,z=q.zero))
if __name__=='__main__':
    try:check(reciprocal())
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

