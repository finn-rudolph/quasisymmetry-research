from principal_basis import load,Tangent
import sympy as sp
def test(N=7):
    ctx,n,F=load()
    D=Tangent(ctx).D
    v=sp.Symbol("v")
    f=F['Q3']
    rows=[]
    for i in range(N):
        vals=[]
        for j in [5,0,1,2]:
            h=f.derivative(j).subs(dict(x=0,p=0,t=0,a=1))
            w=sp.sympify(str(h),locals=dict(s=2*sp.I,b=sp.I*v))
            vals.append(sp.expand(w*(sp.I if j in (5,2) else 1)))
        rows.append(vals)
        f=D(f)
    M=sp.Matrix(rows)
    print("first 2 rows",M[:2,:],flush=True)
    dets=[]
    from itertools import combinations
    for z in combinations(range(1,N),3):
        h=sp.factor(M.extract([0,*z],list(range(4))).det(method="domain-ge"))
        dets.append(h)
        g=sp.factor(sp.gcd_list(dets))
        if len(dets)<=4:print(z,h,flush=True)
        if g.subs(v,-1)==0 and sp.factor(g).is_Mul and sp.cancel(g/(v+1)**7).is_number:break
    print("minors",len(dets),g)
if __name__=="__main__":test()
