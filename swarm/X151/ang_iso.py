from ang_generic import *
def lies(q,A,L,theta=1,N=10):
    g=q.g
    y=g['y']
    M=[branch(q,row,theta) for row in A]
    rows=[branch(q,L,theta)]
    for i in range(N):
        H=rows[-1]
        rows.append([q.red(y*(y+4)*H[j].derivative(q.idx["y"])/2+sum((f*c[j] for f,c in zip(H,M)),q.zero)) for j in range(7)])
    return rows
def ranks(q,A,L,theta,N,pt=1):
    rows=lies(q,A,L,theta,N)
    mat=sy.Matrix([[expr(q,f.subs({'y':pt})).subs(sy.Symbol('J'),sy.I) for f in h] for h in rows])
    cols=mat[:,:5]
    print('pivots',theta,pt,cols.rref()[1],cols.T.rref()[1],flush=True)
    print('null',cols.nullspace()[:1],flush=True)
    ind=cols.T.rref()[1]
    J=cols.rref()[1]
    v=cols[:,list(J)]
    m=mat[:,5:]-v*v[list(ind),:].inv()*mat[list(ind),5:]
    W=m[[i for i in range(mat.rows) if i not in ind],:]
    d,D,i=sy.symbols('d D i')
    print('projection',flush=True)
    H=W.applyfunc(lambda h:sy.expand(h).subs({sy.Symbol("ni")**2*sy.Symbol('I2')**2:i,sy.Symbol("b02"):sy.Symbol("b20")+D}))
    print(H[:4,:].applyfunc(sy.factor),flush=True)
    V=H.col_join(sy.zeros(0,2))
    J=sy.Matrix.hstack(V[:,0].subs(d,0)/sy.I,V[:,0].diff(d)/sy.I,V[:,1].subs({i:0,d:0,D:0}),V[:,1].diff(i),V[:,1].diff(D),V[:,1].diff(d))
    print("rank",J.rref()[1],len(J.nullspace()),"rref",J.rref()[0][:6,:],flush=True)
    return J
if __name__=='__main__':
    q=start()
    A,L=init(q)
    for theta in [1,-1]:
        for pt in [1,2]:ranks(q,A,L,theta,12,pt)
