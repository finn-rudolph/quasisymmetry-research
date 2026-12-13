from hnormal import *
def check(N=8,Y=1,full=0,which=-1):
 q=Normal();q.prepare(2,2,bool(full))
 for ii,dv in enumerate([-sp.Rational(3,4),-sp.Rational(21,11),-sp.Rational(3,8),0]):
    if which>=0 and ii!=which:continue
    print('d',dv,flush=True)
    vals={'d':fmpq(int(dv.p),int(dv.q)) if dv else 0}
    if full:
        q0=Normal();q0.prepare(2,2,True)
    else:q0=q
    from copy import copy
    q1=copy(q0)
    q1.field={k:f.subs(vals) for k,f in q0.field.items()}
    q1.R=q0.R.subs(vals)
    F=list(q1.iterate(N))
    M=q1.matrix(F,Y)
    if full:
        print("full rank test",flush=True)
        M0=M.subs({'m':0})[:,:6]
    else:M0=M
    piv=M0.rref()[1];Z=M0[:,piv]
    rows=Z.T.rref()[1]
    inverse=Z[rows,:].inv()
    if full:
        # higher powers of ell may enter pivots except matrix columns a,b,s,K
        print('invariants',piv,rows,flush=True)
        print('changes',[(i,M[:,i]==M[:,i].subs({'m':0})) for i in range(7)])
        diff=M-Z*inverse*M[rows,:]
        print('all in same linear span?',diff.applyfunc(sp.expand).is_zero_matrix)
        for j in range(7):
            if not diff[:,j].applyfunc(sp.expand).is_zero_matrix: print('err',j,sp.factor(diff[len(rows),j]),flush=True)
    print('rank',piv,rows,flush=True)
    U=sp.Matrix(list(sp.symbols('a b s u v K')))
    Z0=U.copy()
    for j in piv:Z0[j]=0
    X=-inverse*M0[rows,:]*Z0
    for j,t in zip(piv,X):Z0[j]=t
    env={**dict(zip(q1.cols,Z0)), 'J':sp.I,'y':Y,'m':0,'c':0}
    F2=[sp.expand(expr(q1,q1.parts(f).get(2,q1.zero),env)) for f in F]
    rem=sp.Matrix(F2)-Z*inverse*sp.Matrix(F2)[list(rows),:]
    print('kernel linear',list(Z0),flush=True)
    for i,r in enumerate(rem):
        if r:print(i,sp.factor(r),flush=True)
if __name__=='__main__':check(*map(int,sys.argv[1:]))
