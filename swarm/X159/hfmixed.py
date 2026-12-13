"""Eliminate h by exact polynomial division when (X^2+V^2)Y nonzero."""
from hfbase import *
def mix(T,small=True):
    X,V,Y,B,J,U,d,h=T.ctx.gens()
    W=T.xs['K'][10]
    g=X**2+V**2
    r=T.rows[T.labels.index((12,'R'))]
    L=r.derivative(T.idx['h'])
    print('h pivot',L)
    assert L==g*Y**2
    def trans(f):
        co,rem=divmod(f.derivative(T.idx['h']),L)
        assert not rem
        f=f-r*co
        assert not f.derivative(T.idx['h'])
        tab={}
        for m,v in f.to_dict().items():
            m=list(m);m[2]-=m[6]
            assert m[2]>=0
            tab[tuple(m)]=v
        return T.ctx.from_dict(tab)
    T.rows=[trans(f) for f in T.rows+[W]]
    # J!=0 forces V=B=0 by orders 9 and 11.
    if small:
        basis(T,dict(X=1,V=0,B=0),[h*J*Y-1],expected='1')
        basis(T,dict(X=0,V=1,J=0),[h*Y-1],expected='1')
    # At X=1 solve the w=0 equation for U, then split by parity in V,B.
    q=T.rows[-1].subs(dict(X=1,J=0))
    assert q.derivative(T.idx['U'])==8*T.one/3
    val=U-3*q/8
    T.rows=[f.subs(dict(X=1,J=0)).compose(X,V,Y,B,J,val,d,h) for f in T.rows]
    print('post U sizes',list(map(len,T.rows)))
    return T
if __name__=='__main__':
    try:mix(solve(int(sys.argv[1]),False))
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

