"""Series equations at the stationary direction (P), W retained as x^3 K."""
from end2 import *
def generate(n=10,fix=None):
    q=Lift('u');q.lift()
    v,b,s=[q.g[k] for k in 'v b s'.split()]
    mp=dict(v=v+1,b=b+2,s=s-4)
    q.ff={k:q.map(f,**mp) for k,f in q.FF.items()}
    q.R=q.map(q.R0,**mp)
    q.M=M=sp.Matrix([[expr(q,h.derivative(q.idx[k]).subs({j:0 for j in q.vars})) for k in q.vars] for h in q.ff.values()])
    print('linear',M,flush=True)
    G=Fast(q,n)
    G.free[6]=G.free.pop(3)
    if fix:G.free={o:[(s,h.subs(fix)) for s,h in free] for o,free in G.free.items()}
    G.solve(False)
    q.R=q.map(q.N0,**mp)
    T=Fast(q,n);T.xs=G.xs
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    G.NR=[G.zero]+[T.coeff('R',i).compose(X,Y,B,V,A,G.C0,W,d,h) for i in range(1,n+1)]
    return G
def remove(G,verbose=0):
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    H=G.red[6];N=G.NR[6]
    assert H.derivative(G.idx['W'])==-3*G.one/4
    assert not N.derivative(G.idx['W'])
    assert all(not f.derivative(G.idx['W']) for f in G.NR)
    W0=W+4*H/3
    print('H,N coeff h',H.derivative(G.idx['h']),N.derivative(G.idx['h']),flush=True)
    print('C0',G.C0,flush=True)
    F=[f.compose(X,Y,B,V,A,C,W0,d,h) for f in G.red+G.NR]
    hc=N.derivative(G.idx['h'])
    if hc:
        R=[]
        for f in F:
            q,r=divmod(f.derivative(G.idx['h']),hc)
            assert not r and not q.derivative(G.idx['h'])
            R.append(f-q*N)
        F=R
    print('terms',list(map(len,F)),flush=True)
    if verbose:
        for f in F:
            if not f:continue
            u=f.subs(dict(X=1))
            print(len(u),u.factor() if len(u)<26 else list(u.degrees()),flush=True)
    G.extra=[N,W0];G.F=F
    return G
def runX0(G):
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    for mp in [dict(X=0,Y=1),dict(X=0,Y=0,B=1),dict(X=0,Y=0,B=0,V=1),dict(X=0,Y=0,B=0,V=0,A=1),dict(X=1,Y=0)]:
        pol=[f.subs(mp) for f in G.F+G.extra[:1]]
        vs=[k for i,k in enumerate(G.names) if any(f.degrees()[i]>0 for f in pol)]
        print('mp',mp,vs,flush=True)
        if vs:run(pol,vs)
        else:print('constants',list(filter(bool,pol))[:4],flush=True)
def runXY(G,case=1,char=0,tm=45):
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    F=G.F.copy()
    if case==1:
        mp=dict(X=1,V=0)
        vs=['B','A','Y','d','C']
        extra=[C*Y-1]
    else:
        mp=dict(X=1)
        vs=['B','A','Y','d','V','C']
        hc=G.extra[1].derivative(G.idx['h'])
        R=[]
        for f in F:
            q,r=divmod(f.derivative(G.idx['h']),hc)
            assert not r and not q.derivative(G.idx['h'])
            R.append(f-q*G.extra[1])
        F=R
        extra=[C*Y*V-1]
    def remap(f):
        pol=f.subs(mp)
        assert not pol.derivative(G.idx['h'])
        def sub(m):
            key=list(m)
            key[1]-=key[7]
            assert key[1]>=0
            return tuple(key)
        return G.ctx.from_dict({sub(m):val for m,val in pol.to_dict().items()})
    F=[remap(f) for f in F if f]
    print('case',case,'term counts',list(map(len,F)),flush=True)
    return run(F+extra,vs,char,tm)
if __name__=='__main__':
 G=remove(generate(int(sys.argv[1])),1)
 if len(sys.argv)>2:runXY(G,*map(int,sys.argv[2:]))
 else:runX0(G)
