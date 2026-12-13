from spin_series import *
from contextlib import redirect_stdout
import io
def realzero(z):
    return z.subs(J,sy.S.Zero)
def system(sour=None):
    with redirect_stdout(io.StringIO()):a,y=make(0,sour)
    f=[a.sy(y[j]) for j in ("Q","C","M","C43")]
    g,P,X,V,U,I4,n=sy.symbols('g P X V U I4 nu')
    f[3]=fac(sy.expand(f[3]).coeff(J))
    mat,b=sy.linear_eq_to_matrix(f,[V,U,X,I4])
    det=fac(mat.det())
    print("det",det,flush=True)
    print("det after P",fac(det.subs(P,(g-1)/(2*g-1))),flush=True)
    print("det after g=-1/2",fac(det.subs(g,-sy.S.Half)),flush=True)
    for i in [0,1]:
        A=mat.row_join(b)
        if i:A=A.subs(g,-sy.S.Half)
        else:A=A.subs(P,(g-1)/(2*g-1)).applyfunc(fac)
        print('case',i,flush=True)
        for ids in [(0,1),(0,2),(0,3),(1,2)]:
            print(ids,fac(A[ids,:2].det()),flush=True)
        e=A.copy()
        e[:,2]=e[:,-1]
        det=fac(A[:,:-1].det())
        print("xdet",fac(e[:,:-1].det()),flush=True)
        if det:
            x2=fac(e[:,:-1].det()/det)
            print("x2",x2,flush=True)
    return mat,b
if __name__=='__main__':system()
