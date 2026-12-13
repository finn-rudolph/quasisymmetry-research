"""Positive branches for the transported row at the four secondary equilibria."""
from boundary import sp, expr
from end2 import Lift
from verify_unstable import linear
from unstable import Expansion

def check():
    q=Lift('u')
    q.lift()
    a,b,t=[q.g[k] for k in ('a','b','v')]
    q.N0=q.D(q.N0,q.FF)+(7*a-5*b*t)*q.N0
    for j in [0,1,2,3]:
        pt=q.point(0,sp.I,0) if j==0 else q.point(-4,1,j)
        eigen=linear(q,pt)
        assert {r:len(v) for r,v in eigen.items()}==[{2:1},{2:1},{1:1},{2:2,6:1}][j]
        if j<=1:continue
        T=Expansion(q,8 if j==3 else 5,j)
        T.solve()
        X,Y,V,W,d,h=T.ctx.gens()
        if j==2:
            assert T.test(dict(X=1))['basis']=='1'
        if j==3:
            assert 51*Y**3 in [f.subs(dict(X=0)) for f in T.rows]
            assert T.test(dict(X=1))['basis']=='1'
            assert all(not f.subs(dict(X=0,Y=0)) for f in T.rows)
    print("transported secondary tests PASS",flush=True)

if __name__ == "__main__":
    check()
