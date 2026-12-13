"""Substitution of the finite section curves, including the fifth-order row."""
from hfront import *

def check():
    q=build()
    f=q.FF
    g=q.g
    j,u,v,a,b,s,y,m,c,K,z,d=[g[k] for k in 'J u v a b s y m c K z d'.split()]
    for eq in [q.R0,q.N0]:
        assert not eq.subs(dict(u=0,v=0,a=0,b=0,s=0,y=0,K=0))
    a0=d*y/12
    mp=dict(u=q.zero,v=q.zero,a=a0,b=j*a0,s=-j*a0*(1+2*a0),K=q.zero)
    for h in [q.R0,q.N0,*[f[k]-q.D(h,f) for k,h in mp.items()]]:
        assert not q.map(h,**mp)
    assert not q.map(f['y']+2*(1+a0)*y,**mp)
    assert not q.map((1+a0)*f['z']+z*q.D(a0,f)+4*(1+a0)**2*z,**mp)
    print('pure line and moving family H2 with arbitrary z coefficient PASS')
    D=1+4*u
    mp=dict(v=-j*u,b=j*(a+2*u),K=q.zero,y=q.zero,z=q.zero)
    mp['s']=j*(q.map(f['a'],**mp)+a-4*u*u)
    def vanishes(h):
        h=q.map(h,**mp)
        t=int(h.degrees()[q.idx['a']])
        out=q.red(sum(((f0//a**i)*(-u)**i*D**(t-i) for i,f0 in q.parts(h,dict(a=1)).items()),q.zero))
        assert not out,out
    for h in [f['u']+u+2*u*u,q.D(a*D+u,f),*[f[k]-q.D(h,f) for k,h in mp.items()],q.R0,q.N0]:
        vanishes(h)
    print('H1 field, quartic and fifth-order row PASS')
if __name__=='__main__':
    try:check()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

