"""Compute the linear c slope and its mixed terms on H2."""
from hminus import *
def solve_c(q,F,sol,verbose=True):
    v0=['a','b','s','u','K']
    mat=[[q.cut(f,1).derivative(q.idx[k]) for k in v0] for f in F]
    M=sp.Matrix([[sp.Rational(str(z.subs(dict(m=0)))) for z in row] for row in mat])
    ind=M.T.rref()[1]
    inv=M[ind,:].inv()
    if verbose:print('M pivot',ind)
    G=q.g
    _,mo=ratm(mat)
    iy=next((i for i,k in enumerate(v0) if k=='u'))
    # m only enters the u column at z=0.
    assert all(not z.derivative(q.idx['m']) for row in mat for i,z in enumerate(row) if i!=iy)
    u=combine(q,inv,[mat[i][iy] for i in ind])
    r=combine(q,inv,[-F[i].derivative(q.idx['c']).subs(sol) for i in ind])
    # The determinant is the u entry of u. Return scaled coordinates.
    den=u[iy]
    result={k:(q.red(den*R-r[iy]*U) if k!='u' else r[iy]) for k,R,U in zip(v0,r,u)}
    for row,f in zip(mat,F):
        assert not q.red(den*f.derivative(q.idx['c']).subs(sol)+sum((row[j]*result[k] for j,k in enumerate(v0)),q.zero))
    if verbose:
        print('den',den)
        for k,h in result.items():print('c response',k,h if k in ['K','u'] else len(h))
    return M,ind,inv,den,result
def run(n=7,broad=False):
    q=fullnormal(setup(),2,val=fmpq(-3,4))
    h,mat=rows(q,2,n)
    P=rank(q,mat if broad else [[k.subs(dict(z=0,x=0)) for k in row] for row in mat])
    h0=[f.subs(dict(z=0,x=0)) for f in h]
    M,ind,inv,den,C=solve_c(q,h0,{k:0 for k in q.cols})
    j,b11,I,m=[q.g[k] for k in 'J b11 I2 m'.split()]
    # linear v vector obtained from the graph of X153
    g=q.g
    a=-q.one*5/4+(I*I-3*j*b11)*m
    V=dict(a=a,b=a+2*q.one,v=q.one,u=q.one,c=q.zero,K=q.zero)
    # solve s from first row
    t=h0[0]
    t=q.cut(t,1)
    V['s']=-q.map(t,**V)/t.derivative(q.idx['s']).to_dict()[tuple([0]*len(q.names))]
    assert all(not q.map(q.cut(f,1),**V) for f in h0)
    C.update(c=den,v=q.zero)
    def bilinear(f):
        h=q.parts(f).get(2,q.zero)
        return q.map(h,**{k:V[k]+C[k] for k in q.cols})-q.map(h,**V)-q.map(h,**C)
    VC=combine(q,P,[bilinear(f) for f in h0])
    H=basis(q,VC)
    print('vc rank',len(H))
    return q,h,P,V,M,VC,C,den
if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

