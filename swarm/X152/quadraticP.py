"""Degree-two activation alone on X153's isotropic section."""
from clockP import generate,remove,Matrix,sp,expr,fmpq
from P_reduce import transformed

def build(n):
    G=generate(n)
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    def col(k,i,x=0):
        return G.xs[k][i].compose(X,Y,B,V,A,G.C0,W,d,h) if i else G.one*x
    a=[col('a',i) for i in range(n+1)]
    x=[col('x',i) for i in range(n+1)]
    lam=[a[i]-sum(col('b',r,2)*col('v',i-r,1) for r in range(i+1)) for i in range(n+1)]
    U=[G.zero]*(n+1)
    U[4]=-G.red[4]/2
    for i in range(5,n+1):
        U[i]=-sum((x[r]+2*a[r]+3*lam[r])*U[i-r] for r in range(1,i+1))/(2*i-8)
    G.red=[f+2*j for f,j in zip(G.red,U)]
    G.NR=[f+4*(sum(lam[r]*U[i-r] for r in range(i+1))-2*U[i])/15 for i,f in enumerate(G.NR)]
    print('fourth',G.NR[4],flush=True)
    print('A2',G.NR[4].derivative(G.idx['A']).derivative(G.idx['A']),flush=True)
    print('W in U',[i for i,f in enumerate(U) if f.derivative(G.idx['W'])])
    G=remove(G)
    assert not G.F[4] and not G.F[n+5]
    G.F[4],rem=divmod(G.F[5],X)
    assert not rem and G.F[4].derivative(G.idx['A']).derivative(G.idx['A'])==240*G.one
    G.top=U[4]
    return G

def main():
    import sys
    n=int(sys.argv[1])
    G=build(n)
    for i in [1,2]:
        a=Matrix()
        a.setup(G,i,int(sys.argv[1+i]))
        a.solve(int(sys.argv[4]))
    print('finished')
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)

