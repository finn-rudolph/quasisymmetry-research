"""Positive-mode curve tests at the four relevant fixed points."""
from unstable import *
def angular(q):
    g=q.g
    x,t,a,b,s,y,W=[g[k] for k in 'x v a b s y K'.split()]
    F=q.FF
    r=b-2*t
    P=16*r*r-(3*y*y+16*y+32)*t*t+2*(y+4)**2
    S=(y/4-2)*b-t*(y*y/16+y)
    mp=dict(x=q.zero,a=-y/4,s=S,K=q.zero)
    def reduction(f):return divmod(q.map(f,**mp),P)[1]
    for f in [q.R0,q.N0]+[q.D(f,F) for f in [P,a+y/4,s-S,x,W]]:
        assert not reduction(f)
    assert F['v']==b*(t*t-1)
    assert not reduction(F['y']-2*(1+y/4)*y)
    print('invariant angular graph PASS',flush=True)
    # At t=1,r=y=0, t-1 has no linear part. Check the tangent dynamics.
    u=g['u']
    mp2=dict(v=1+u,b=2*(1+u)+b)
    assert q.parts(q.map(P,**mp2),dict(b=1,u=2,y=1))[2]==16*b*b-y*y-64*u
    dr=q.map(q.map(q.D(r,F),**mp),**mp2)
    assert q.parts(dr,dict(b=1,u=2,y=1))[1]==2*b
    for B in [1,3]:
        point=dict(v=t,x=q.zero,b=B*t,s=(-3*B+3)*t,y=-4*q.one,a=q.one,K=q.zero)
        for f in [P,s-S]+[F[k]-point[k].derivative(q.idx['v'])*F['v'] for k in q.vars]:
            assert not q.map(f,**point)
    print('angular tangent and both Y=-4 lines PASS',flush=True)
def linear(q,pt):
    vs=q.vars
    rows=[q.FF[k] for k in vs]+[q.R0,q.N0]
    assert all(not sp.expand(expr(q,h,pt)) for h in rows)
    L=sp.Matrix([[sp.expand(expr(q,h.derivative(q.idx[k]),pt)) for k in vs] for h in rows])
    M=L[:7,:];LL=L[7:,:]
    K=sp.Matrix.vstack(*[LL*M**i for i in range(7)])
    eig=sp.factor(M.charpoly().as_expr())
    allow={}
    for z in M.eigenvals():
        vectors=(M-sp.eye(7)*z).col_join(LL).nullspace()
        if z.is_positive and vectors:allow[z]=vectors
    print('point',pt['v'],pt['b'],pt['y'],'spectrum',eig,'rank',K.rank(),'positive vectors',[(z,[list(v) for v in V]) for z,V in allow.items()],flush=True)
    return allow
def calc():
    q=Lift('u');q.lift(True);q.lift()
    angular(q)
    L=linear(q,q.point(0,sp.I,0))
    assert L=={2:[sp.Matrix([0,sp.I/4,-sp.S.One/4,-sp.I/4,-sp.I/2,1,0])]}
    for B in [1,2,3]:
        M=linear(q,q.point(-4,1,B))
        assert {k:len(s) for k,s in M.items()}=={1:{2:1},2:{1:1},3:{2:2,6:1}}[B]
        if B==1:
            assert M[2][0]==sp.Matrix([0,1,0,1,0,0,0])
            continue
        T=Expansion(q,8 if B==3 else 3,B)
        T.solve(False)
        X,Y,V,W,d,h=T.ctx.gens()
        if B==2:
            assert T.rows==[-3*X**3*(6784*d+5809)/3584,X**3*(197504*d+239499)/26880]
            assert 6784*239499!=197504*5809
            print('B=2 incompatible cubics PASS',flush=True)
        if B==3:
            assert 51*Y**3 in [f.subs(dict(X=0)) for f in T.rows]
            assert T.test(dict(X=1))['basis']=='1'
            assert all(not f.subs(dict(X=0,Y=0)) for f in T.rows)
            print('B=3 forces X=Y=0 PASS',flush=True)
    print('UNSTABLE PASS',flush=True)
if __name__=='__main__':calc()
