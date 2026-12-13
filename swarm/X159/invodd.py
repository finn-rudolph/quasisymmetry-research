"""Verify uniform linear cancellation on the V direction at D=-3/4."""
from invnorm import *
def verify(n):
    q=init(fmpq(-3,4))
    g=q.g
    j,B,I,m,y=[g[k] for k in 'J b11 I2 m y'.split()]
    h,mat=data(q,n)
    # With q.R0 on the first line, the L times part must cancel as well as M.
    a=-q.one*5/4+(I**2-3*j*B)*m
    V=dict(a=a,b=a+2*q.one,v=q.one,u=q.one,c=q.zero,z=q.zero,H=q.zero)
    # determine s via the second equation, which has a nonzero s column
    t=q.cut(h[1],1)
    den=t.derivative(q.idx['s'])
    print('s coefficient',den)
    V['s']=g['s']-q.map(t,**V)/next(iter(den.to_dict().values()))
    print('V direction',V,flush=True)
    assert V['s'].subs(dict(m=0))==q.one*3/16
    for k,f in enumerate(h):
        f=q.map(q.cut(f,1),**V)
        assert not f,(k,f)
    print('V linear cancellation through',n-1)
    # Through quadratic order modulo errors o(V^2 + |u-v|) at m=x=0.
    T=q.fn['u']-q.fn['v']
    print('u-v rate',T//(g['u']-g['v']) if not divmod(T,g['u']-g['v'])[1] else T)
    def leading(f):
        f=f.subs(dict(m=0,x=0))
        t=q.cut(f,1)
        assert not q.map(t,u=g['v'])
        coeff=t.derivative(q.idx['u'])
        quad=q.map(f-t,**V).subs(dict(m=0))
        return coeff,quad
    val=[leading(h[i]) for i in (0,2)]
    print('Delta, V^2 coefficient',val)
    assert val==[(q.one*(-1)/16,-4*q.one),(q.one*3/16,8*q.one)]
if __name__=='__main__':
    try:verify(6)
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

