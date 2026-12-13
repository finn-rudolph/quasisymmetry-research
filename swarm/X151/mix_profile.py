from infty_series import *
from sympy import Rational as rat
from fast_hard import begin,fast
from top_inf import load
def eq(r,h):
    v=coeff(r,h,dict(ni=1/sy.Symbol("nu")))
    return v
def fbase(source):
    r=begin(Infinity(3,2,source))
    g=r.g
    r.replace(dict(c03=g["c21"]))
    y=fast(r,3)
    m=r.pivot(y["M"],"c30")
    c=y["C"]
    r.replace(dict(c30=m))
    f3=r.map(c,c30=m)
    y=fast(r,4)
    assert not y["C"].subs({"S":0})
    f4=r.map(y["C"],S=r.one)
    return [eq(r,z) for z in (m,f3,f4)]
def lbase(source,j=0):
    r=Infinity(j,2,source)
    g=r.g
    r.replace(dict(b11=r.zero,b02=g["b20"]+(r.D-7)/12))
    m=r.pivot(r.evaluate(0)["M"],"c30")
    r.replace(dict(c30=m))
    one=r.step(1,0)
    assert not any(one.values())
    l1=r.U[1]-g['t']
    lsubs=r.pivot(l1,"j2")
    r.replace(dict(j2=lsubs))
    two=r.step(2,0)
    assert not r.U[2] and not r.V[1] and not r.X[1]
    v=r.pivot(two["M"],"I4")
    l2=r.map(two["C43"],I4=v)
    return [eq(r,z) for z in (m,l1,l2,r.D)]
def test(source=None):
    if source is None:source=load(2)
    m,f3,f4=fbase(source)
    n,d,I,t,j2,c12,b20,C,W,Z,R,G=sy.symbols("nu d I2 t j2 c12 b20 C W Z R G")
    for j in [0,1]:
        q,l1,l2,d0=lbase(source,j)
        print("case",j,d0,flush=True)
        e=[]
        for h in [m-q,f3,f4,l1,l2]:
            z=sy.factor(h.subs({d:d0,I:W/n,t:Z/n,j2:R*n,c12:(C-3*b20)/4}))
            print(z,flush=True)
            assert z.as_numer_denom()[1].free_symbols<={n} and len(sy.Add.make_args(sy.expand(z.as_numer_denom()[1])))==1
            e.append(z.as_numer_denom()[0])
        A,v=sy.linear_eq_to_matrix(e[:4],[W,Z,C,R])
        print("rank",A.rank(),A.row_join(v).rank(),flush=True)
        sol=sy.solve(e[:4],[W,Z,C,R],dict=True)
        print(sol,flush=True)
        if j==0:
            assert A.rank()==3 and A.row_join(v).rank()==4
            continue
        assert A.rank()==4 and len(sol)==1
        w=sy.factor(e[-1].subs(sol[0]))
        print("equation",w,flush=True)
        print("n4",sy.solve(w.subs(n**4,G),G),flush=True)
        assert sy.Poly(w.subs(n**4,G),G).degree()==1
        assert sy.solve(w.subs(n**4,G),G)[0]<0
if __name__=='__main__':test()
