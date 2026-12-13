from ang_generic import *
def circle(q,vals,t):
    g=q.g
    return [q.map(h,b=-t*g['v'],y=q.ctx.constant(-4)) for h in vals]
def mat(q,A,L,t,N=10):
    g=q.g
    v=g['v']
    M=[circle(q,h,t) for h in A]
    rows=[circle(q,L,t)]
    for i in range(N):
        h=rows[-1]
        rows.append([q.red(-t*v*(1+v*v)*h[j].derivative(q.idx["v"])+sum((f*r[j] for f,r in zip(h,M)),q.zero)) for j in range(7)])
    return M,rows
def compute(q,A,L,t,N,pt=2):
    M,rows=mat(q,A,L,t,N)
    for row in M+rows[:1]:
        print([str(pretty(q,h)) for h in row[:5]],flush=True)
    H=sy.Matrix([[expr(q,f.subs(dict(v=pt))) for f in h] for h in rows])
    V=H[:,:5]
    print('pivots',V.rref()[1],V.T.rref()[1],flush=True)
    print('null',V.nullspace(),flush=True)
    J=V.T.rref()[1]
    I=V.rref()[1]
    W=V[:,list(I)]
    R=H[:,5:]-W*W[list(J),:].inv()*H[list(J),5:]
    print("held",R[len(J):len(J)+2,:].applyfunc(sy.factor),flush=True)
    return V,R
if __name__=='__main__':
    q=start()
    A,L=init(q)
    for t in [1,3]:compute(q,A,L,t,9)
