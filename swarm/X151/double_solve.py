from double import *
def test(case=0):
    a,F=load(0)
    w=oncurve(a,F,YS[case])
    i,t,n,h=sy.symbols("i t n h")
    b02,b20,c30,I4,c12,j2=sy.symbols("b02 b20 c30 I4 c12 j2")
    env=dict(nu=n,ni=1/n,I2=n*i,T10=n*t)
    p={(x,z):coeff(a,g,env) for (x,y,z),g in w.items() if not y}
    def num(y):
        y=sy.factor(y)
        f=sy.factor(y.as_numer_denom()[0])
        while f and f.subs(n,0)==0:f=sy.cancel(f/n)
        return sy.factor(f)
    def solve(tag,j):
        u=sy.factor(p[tag])
        r=sy.factor(j-u/u.diff(j))
        assert j not in r.free_symbols
        print("solve",tag,j,"pivot",u.diff(j),flush=True)
        for k in p:
            p[k]=sy.expand(p[k].subs(j,r))
    solve(("Q",2),b02)
    solve(("Q",0),b20)
    solve(("M",4),c30)
    solve(("C",4),c12)
    for key in [("Q",-2),("C",2),("C",-2),("M",-6)]:
        print(key,num(p[key]),flush=True)
    u=num(p["Q",-2])
    v=sy.solve(u.subs(n*n,h),h)[0]
    print("n2",v,flush=True)
    pols=[]
    for key in [("C",2),("C",-2),("M",-6)]:
        y=sy.factor(num(p[key]).subs(n*n,v).as_numer_denom()[0])
        print(key,y,flush=True)
        pols.append(y)
    a,b,c=pols
    for X in (i,t):
        G=sy.gcd(sy.resultant(a,b,X),sy.resultant(a,c,X))
        print("gcd",X,sy.factor(G),flush=True)
if __name__=='__main__':
    import sys
    test(*map(int,sys.argv[1:]))
