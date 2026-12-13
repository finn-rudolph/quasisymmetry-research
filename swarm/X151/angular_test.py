"""First variation of the polar leading Lie constraints on the angular family."""
from project_four import Project,derive,group,weights
from flint import fmpq
import sympy as sy

def test(N=6):
    r,F=derive()
    w=Project(r,1)
    H=group(r,F['R'],**weights)
    f,g=H[6],H[5]
    jets=[]
    for i in range(N+1):
        print("jet",i,len(f),len(g),flush=True)
        jac=[r.red(r.k**2*f.derivative(r.idx[t])) for t in ["x","a","b","b1"]]
        jets.append([f]+jac+[r.red(r.k**2*g)])
        if i<N:f,g=w.D(f,0),w.D(g,0)+w.D(f,1)
    for sign in (1,-1):
        t=fmpq(1,7)
        b=-2*t+sign*fmpq(10,7)
        env=dict(p=1,T=t,G=1+t*t,gi=1/(1+t*t),x=0,a=0,b=b,b1=-2*b)
        rows=[]
        for jet in jets:
            row=[sy.sympify(str(p.subs(env))) for p in jet]
            assert row[0]==0
            rows.append(row[1:])
        M=sy.Matrix(rows)
        print("angular",sign,t,b,M[:2,:],flush=True)
        u=M[:,:4]
        print("pivots",u.T.rref()[1],flush=True)
        basis=u.T.nullspace()
        print("remainders",[sy.factor(v.dot(M[:,4])) for v in basis],flush=True)
        if len(basis)>0 and u[:4,:].det()!=0:print("solution",sy.simplify(u[:4,:].inv()*(-M[:4,4])),flush=True)
if __name__=='__main__':
    import sys
    test(*map(int,sys.argv[1:]))
