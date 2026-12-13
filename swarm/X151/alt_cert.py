"""Alternative zero-y branch. Exact normal determinant by Taylor coefficients at t=1."""
from alt_rank import *
def tmat(M,t,o,N):
    # Taylor coefficient matrices, computed by exact polynomial long division
    def one(z):
        a,b=sy.fraction(sy.cancel(z))
        e=sy.Symbol('e')
        a=sy.Poly(a.subs(t,o+e),e)
        b=sy.Poly(b.subs(t,o+e),e)
        assert b.nth(0)
        x=[]
        for j in range(N+1):
            x.append(sy.cancel((a.nth(j)-sum(b.nth(i)*x[j-i] for i in range(1,min(j,b.degree())+1)))/b.nth(0)))
        return x
    vals=[one(h) for h in M]
    return [sy.Matrix(M.rows,M.cols,[z[j] for z in vals]) for j in range(N+1)]
def check():
    q=full()
    A,L,t=initial(q)
    print('field',A,flush=True)
    print('residual',L,flush=True)
    N=7
    for u in [1,2]:
        H=tmat(A,t,u,N)
        B=tmat(L,t,u,N)
        rows=[B[0]]
        for i in range(N):
            B=[4*u*(k+1)*B[k+1]+4*k*B[k]+sum((B[j]*H[k-j] for j in range(1,k+1)),B[0]*H[k]) for k in range(len(B)-1)]
            rows.append(B[0])
        M=sy.Matrix.vstack(*rows)
        print('t',u,'pivots',M.rref()[1],M.T.rref()[1],flush=True)
        print('det',M[:6,:].det(),flush=True)
        assert M[:6,:].det()!=0
        print('null',M.nullspace(),flush=True)
if __name__=='__main__':check()
