from hnormal import *
def check(N=7,Y=1,which=-1):
 q=Normal();q.prepare(2,1,True)
 D=sp.Symbol("d")
 for ii,dv in enumerate([-sp.Rational(3,4),-sp.Rational(21,11),-sp.Rational(3,8),0]):
    if which>=0 and ii!=which:continue
    print('d',dv,flush=True)
    from copy import copy
    q1=copy(q)
    vals={'d':fmpq(int(dv.p),int(dv.q)) if dv else 0}
    q1.field={k:f.subs(vals) for k,f in q.field.items()};q1.R=q.R.subs(vals)
    F=list(q1.iterate(N));M=q1.matrix(F,Y)
    M0=M.subs({'m':0})[:,:6]
    piv=M0.rref()[1];Z=M0[:,piv]
    rows=Z.T.rref()[1]
    inverse=Z[rows,:].inv()
    print('indices',piv,rows,flush=True)
    print('changes',[(i,M[:,i]==M[:,i].subs({'m':0})) for i in range(7)])
    diff=M-Z*inverse*M[rows,:]
    print('all in same linear span?',diff.applyfunc(sp.expand).is_zero_matrix)
    for j in range(7):
        if not diff[:,j].applyfunc(sp.expand).is_zero_matrix: print('err',j,sp.factor(diff[len(rows),j]),flush=True)
    if ii==0:
        W=M[:,piv]
        U=-(W[rows,:].inv(method="DM")*M[rows,[4,6]]).applyfunc(sp.expand)
        for j in [3,4]:print('velocity',piv[j],[sp.factor(h) for h in U[j,:]],flush=True)
if __name__=='__main__':check(*map(int,sys.argv[1:]))
