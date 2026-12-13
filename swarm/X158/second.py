"""Second order along the angular graph by differentiating in its normal ideal."""
from vertical import base
from boundary import expr,sp,fmpq


def check():
    q,M,L,V,rem=base(True)
    R=[]
    pt=dict(y=4,v=fmpq(3,2),b=fmpq(-1,2))
    def dz(f):
        return sum(v*f.derivative(q.idx[k]) for k,v in zip(['b','v','y'],V))
    for i in range(8):
        R.append([sp.expand(expr(q,f.subs(pt))) for f in L])
        if i<7:
            L=[rem(q.red(dz(f)+sum(h*m[j] for h,m in zip(L,M)))) for j,f in enumerate(L)]
    T=sp.Matrix(R)
    assert not T[:,:6].free_symbols
    print('columns x,A,s-s0,P+Hr,U,W')
    print(T[:,:6],flush=True)
    print('first six determinant',T[:6,:6].det(),flush=True)
    assert T[:6,:6].det()!=0
    # r^2 is a separate column after W=o(r^2).
    M=T[:,:5]
    assert M[:5,:].det()!=0
    col=T[:,6]
    syms=sorted(col.free_symbols,key=str)
    print('quadratic symbols',syms,flush=True)
    n=sp.Symbol('n')
    # Use columns for monomials in profile constants.
    cols={}
    for i,f in enumerate(col):
        for mon,co in sp.Poly(f,*syms,domain=sp.QQ).terms():
            m=sp.prod(z**e for z,e in zip(syms,mon))
            cols.setdefault(m,sp.zeros(8,1))[i]=co
    mon=cols.pop(n**2)
    print('profile terms',list(cols),flush=True)
    B=sp.Matrix.hstack(M,*cols.values(),mon)
    print('ranks',B[:,:-1].rank(),B.rank(),flush=True)
    v=next(w for w in B[:,:-1].T.nullspace() if w.dot(mon))
    v/=v.dot(mon)
    assert (v.T*M).is_zero_matrix and sp.expand(v.dot(col))==n**2
    print('multipliers',list(v),flush=True)
    print('exact result',sp.expand(v.dot(col)),flush=True)


if __name__=='__main__':check()
