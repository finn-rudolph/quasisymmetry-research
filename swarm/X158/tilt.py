"""Lift H1 in the presence of the scalar U=y c^3 (c2+X d2/n)."""
from boundary import sp
from hnormal import Normal,expr


def test(order):
    q=Normal()
    q.prepare(1,order,order==1)
    # In this chart x is a spare variable. Use it for U.
    x,u,a,z,c,m,n,v,j=(q.g[k] for k in 'x u a z c m n v J'.split())
    assert all(not f.derivative(q.idx['x']) for f in [q.R]+list(q.field.values()))
    q.wt['x']=1
    q.cols.insert(6,'x')
    lam=1-2*j*n*c*(u+v)*m+n*n*c*c*(1-m*m) if order==1 else 1
    q.field['x']=q.cut((2*(u-1-a+u*z)-2*lam)*x,order)
    q.R+=2*u*x
    return q


def lift():
    N=9
    q=test(1)
    M=q.matrix(list(q.iterate(N)))
    piv=[0,1,2,3,5,6]
    print('columns',q.cols,flush=True)
    Z=M.subs(sp.Symbol('m'),0)[:,piv]
    det=sp.factor(Z[:6,:].det(method='domain-ge'))
    print('det',det,flush=True)
    assert det!=0
    inv=Z[:6,:].inv(method='DM')
    assert (M-Z*inv*M[:6,:]).applyfunc(sp.expand).is_zero_matrix
    assert Z==M[:,piv]
    vec=sp.Matrix([0,0,0,0,1,0,0])
    for i,y in zip(piv,-inv*M[:6,4].subs(sp.Symbol('m'),0)):
        vec[i]=sp.factor(y)
    assert (M[:,:7].subs(sp.Symbol('m'),0)*vec).applyfunc(sp.expand).is_zero_matrix
    print('kernel with c=0,y=1',list(vec),flush=True)
    q=test(2)
    mp=dict(u=1,z=sp.Rational(1,5),J=sp.I,**dict(zip(q.cols,vec)))
    rhs=sp.Matrix([sp.expand(expr(q,q.parts(f).get(2,q.zero),mp)) for f in q.iterate(N)])
    residual=rhs-Z*inv*rhs[:6,:]
    eq=[sp.factor(f) for f in residual[6:]]
    print('projected',eq,flush=True)
    assert set.union(*(f.free_symbols for f in eq))=={sp.Symbol('d')}
    assert sp.gcd_list(eq)==1
    print('H1 exclusion pass')


if __name__=='__main__':lift()
