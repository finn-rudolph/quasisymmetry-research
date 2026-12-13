"""Use the fourth-order row to cancel amplified terms in the fifth-order row."""
from hfull import *
def generic(q,depth,at_unit=False):
    g=q.g
    a,b,s,u,v,y,z,m,j,n,c,I,B,d,K,P=[g[k] for k in 'a b s u v y z m J n c I2 b11 d K Pi'.split()]
    # z reused now for f=n c ell z_old ; K=w, H=B5.
    q.wt={k:1 for k in 'a b s u v y z c'.split()};q.wt.update(K=2,H=2)
    if at_unit:q.wt.update(a=0,b=0,s=0,y=0,H=1)
    q.dpt=depth
    C=j*n*c
    L=q.lam
    def cut(t):return q.cut(q.red(t),depth)
    q.ff={k:cut(t) for k,t in q.FF.items() if k not in ('z','x')}
    q.ff['s']=cut(q.FF['s'].subs(dict(z=0))-z/2)
    q.ff['z']=cut((-2*a-3*L+2*C)*z)
    q.ff['H']=cut((-2*a-5*L)*g['H'])
    q.r=cut(q.Q+z*(-8*v-2*b+(7*n*m-2*I)*c))
    pp=q.pdict['pp']
    t1=a*v+b*u
    q.F=dict(q.FF)
    q.F['s']=q.FF['s'].subs(dict(z=0))-z/2
    q.F['z']=(-2*a-3*L+2*C)*z
    q.h=cut(Nlift(q,False)+g['H']+
        z*(-64*v+112*m*c*n-16*c*I+112*u*v-148*u*m*c*n+24*u*I*c-32*t1+
        C*(-60*v+57*m*n*c-4*I*c+12*g['b02']*c*g['ni']+6*pp*c*g['ni']))/15)
    mu=2*u-2-2*a-3*L+2*C-L*C*sum([(-C)**i for i in range(depth+1)],q.zero)
    q.sp=cut(q.D(q.r,q.ff)-mu*q.r)
    q.comb=cut(q.h-2*(q.sp-(2*u-C)*q.r)/15)
    return q
