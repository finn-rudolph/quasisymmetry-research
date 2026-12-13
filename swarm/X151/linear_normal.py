from principal_basis import load,Tangent
import sympy as sp
def test():
    ctx,names,F=load()
    x,p,t,a,b,s=ctx.gens()
    D=Tangent(ctx).D
    q=sp.Symbol("v")
    for r in [1,0]:
        mats=[]
        for key in ['Q3','C43','C42','Q4']:
            f=F[key]
            for i in range(3):
                v=[]
                for j in [5,0,1,2]:
                    w=f.derivative(j).subs(dict(x=0,p=0,t=0,a=r))
                    if not r:w=w.subs(dict(b=1,s=0))
                    v.append(sp.factor(sp.sympify(str(w),locals=dict(s=2*r*sp.I,b=q))))
                mats.append(v)
                f=D(f)
        M=sp.Matrix(mats)
        print("a",r,flush=True)
        for i in range(0,12,3):print(M[i,:],flush=True)
        if r:
            L=sp.simplify(M[:,1:]-M[:,0]*M[0,1:]/M[0,0])
            print("rows",[[sp.factor(z) for z in L[i,:]] for i in range(1,6)],flush=True)
            print("rank",L.rank(),flush=True)
            x=sp.Symbol('x')
            print('minors',sp.factor(sp.gcd_list([L.extract([1,i,j],[0,1,2]).det() for i in range(2,6) for j in range(i+1,8)])),flush=True)
        else:print("rank",M.rank())
if __name__=='__main__':test()
