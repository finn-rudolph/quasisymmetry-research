"""Exact endpoint bounds when the leading speed vanishes at k=0."""
from slow_red import forms,reduce,fronts,raw,sp

def main():
    r,F=raw()
    g=r.g
    J,n,h,s,V,U,I,B=(g[t] for t in "J nu ki s V0 V1 I2 b11".split())
    h=h*h
    K=I**2-3*J*B
    D=2*g['b02']-4*g['b20']-g["pp"]
    Q=F['Q2']
    fs=forms(r,F,5)
    C=reduce(r,F['C32'],fs,0)
    for e,a in [(0,0),(2,0),(2,4),(1,1),(1,2),(1,0)]:
        w,q=fronts(r,Q,e,a)
        z,c=fronts(r,C,e,a)
        assert w==2+e+a and z==3*e+a
        print("e,gamma",e,a,"Q2",w,len(q),"reduced C32",z,len(c))
        if e==1:
            print(q,c)
            assert r.red(3*q-4*J*n*h*(s*(V+(K if not a else 0))-3*U))==0
            assert r.red(c-J*s**3*(46*V+(4*K if not a else 0))/3-(31*J*s*V**2/2 if a==2 else 0))==0
    a,t=sp.symbols('a t')
    Vscale=-t*(t+a)
    ans=sp.factor((t*(46*t*t/3+31*Vscale/2)).subs(t,-6*a))
    print('Q2 into C32 on gamma=2e, dividing by J V L^3',ans)
    assert ans==-522*a**3
    # Remaining test when s has a pole and V tends to zero.
    kill=dict(I2=0,b11=0)
    Q,C=Q.subs(kill),C.subs(kill)
    H=reduce(r,F["Q3"].subs(kill),{i:f.subs(kill) for i,f in fs.items()},2)
    for e,gamma in [(0,0),(2,-2),(1,-1)]:
        b,q=fronts(r,Q,e,gamma)
        d,c=fronts(r,C,e,gamma)
        f,y=fronts(r,H,e,gamma)
        assert (b,d,f)==(2,2*e,2+3*e)
        print("e,gamma",e,gamma,"Q2",b,len(q),"reduced C32",d,len(c),"reduced Q3",f,len(y))
        if e==1:
            print(q,c,y)
            assert r.red(3*q-4*J*n*h*(s*V-3*U)-n**2*h*(-4*D-6))==0
            assert r.red(12*c-s*s*(184*J*s*V-16*n*D-45*n))==0
            assert r.red(9*y-h*s**3*(-62*J*n*D-129*J*n-572*s*V))==0
    det=sp.Matrix([[8,-2,-3],[184,-16,-45],[572,-62,-129]]).det()
    print('determinant',det)
    assert det!=0
    print("EXACT_SLOW_ZERO_CHECK_PASS")
if __name__=='__main__':main()
