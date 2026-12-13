"""Horizon in the X chart with the scaled quadratic oscillator z."""
from wide import Recurrence,expr,sp,qq,linear
from horizon import Horizon
from n_face import split,coeff
from collections import defaultdict
from flint import fmpq,fmpq_mpoly
from pathlib import Path
import io,contextlib,sys
def Nlift(q,boundary=True):
    """Map N/(G X^5) before applying the field. Preserve as many mixed terms as needed."""
    g=q.g
    j,u,v,a,b,s,y,m,c,K,z,n,ni=[g[k] for k in 'J u v a b s y m c K z n ni'.split()]
    with contextlib.redirect_stdout(io.StringIO()):
        r,raw=split()
    table=coeff(r,raw['N'])
    terms=defaultdict(lambda:q.zero)
    for (r0,s0,e,L,vs),poly in table.items():
        pp=int(min(r0,s0)>0)
        C=e-2*s0+2*pp
        M=1-pp-L
        k=max(-M,0)
        assert C>=2*k,(r0,s0,e,L,vs,poly)
        if boundary and (C!=2*k or M+k):continue
        for d in poly:assert set(dict(d))<=set(q.names)
        h=q.ctx.from_dict({tuple(dict(d).get(t,0) for t in q.names):co for d,co in poly.items()})
        h=q.map(h,**q.pdict,x=q.one)
        T=(u+j*v)**(r0-pp)*(u-j*v)**(s0-pp)*y**(1-pp)
        terms[vs]+=q.red(h*c**(C-2*k)*m**(M+k)*y**k*(u*u+v*v)**k*T)
    jet={}
    for tag,sign in [('R',1),('q',-1)]:
        h=q.one
        for i in range(6):
            jet[tag+str(i)]=h
            if i<5:h=q.red(q.D(h,q.field if boundary else q.F)+(a+sign*j*b+i*q.lam)*h)
    out=q.zero
    for vs,h in terms.items():
        for k in vs:h=q.red(h*jet[k])
        out+=h
    out=q.red(out)
    if boundary:assert not out.derivative(q.idx['J'])
    if boundary:
        out=q.red(out+(q.combo-g['H'])*out.derivative(q.idx['c30'])/9)
        profiles=[k for k in q.names[q.idx['b20']:] if out.degrees()[q.idx[k]]>0]
        assert not profiles,profiles
    return out
def build(withN=True):
    with contextlib.redirect_stdout(io.StringIO()):
        q=Horizon().extend()
    q.lam=q.one
    q.vars=list(q.field)+['z']
    g=q.g
    j,u,v,a,b,s,y,m,c,K,z,n,ni=[g[k] for k in 'J u v a b s y m c K z n ni'.split()]
    F=q.FF=dict(q.field)
    F['z']=(2*u-4-2*a)*z
    q.R0=q.R+2*u*z
    if withN:
        out=Nlift(q)
        q.N0=out+4*((a-2*u)*u-b*v)*z/15
    return q
def point(q):
    return {v:0 for v in q.vars}
def main():
    q=build()
    print(q.vars)
    print('N',len(q.N0),'u=v=0',q.N0.subs(dict(u=0,v=0)))
    print('R',len(q.R0),'u=v=0',q.R0.subs(dict(u=0,v=0)))
    L=linear(q,point(q),show=False)
    print('M',L[:-2,:])
    print('linear R,N',L[-2:,:])
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

