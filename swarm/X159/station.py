"""Leading equilibria for a full p with diverging G."""
from wide import wide,expr,sp
def test(q):
    x,a,t,w,u=sp.symbols("x a t w u")
    for kind in ('ordinary','signed'):
        loc=dict(y=0,K=0,u=u,x=x,a=a)
        if kind=='ordinary':
            loc.update(v=t,b=0,s=0)
            ns=(u,x,t,a)
        else:
            loc.update(v=1,b=a-w,s=(a-w)*w)
            ns=(u,x,a,w)
        R=[sp.expand(expr(q,L,loc)) for L in [*q.FF.values(),q.R0,q.H0]]
        assert all(L.free_symbols<=set(ns) for L in R)
        G=sp.groebner(R,*ns,order='grevlex',domain=sp.QQ)
        print(kind,'basis',list(map(sp.factor,G)),flush=True)
        targets=[u,x+4*a,a**2,t**2+1-a] if kind=='ordinary' else [u,x+2*a,w+2,a*(a-1)]
        for r in targets:assert not G.reduce(sp.expand(r))[1]
    # At t large, x=-13/5, a=1, lambda=x, H=0
    xv=sp.Rational(-13,5)
    B=-4+7-8+5*xv/2+21*xv**2/8+13*xv/4
    print('large slope',sp.factor(1-xv-B))
    assert 1-xv!=B
if __name__=='__main__':
    try:test(wide())
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

