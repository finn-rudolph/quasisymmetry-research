from scaled_order import *
def tail(maxm=4):
    r,F=low(maxm)
    e=r.g
    x,l,n=e["x"],e["l0"],r.nu
    M=F['Q3']
    M1=r.D(M)
    keys=list(F)
    d=sy.Symbol('d')
    V=sy.Symbol('v')
    env=dict(x=1,l0=V,pp=2-4*sy.Symbol('b20')+2*sy.Symbol('b02')-d)
    for name,y in dict(F,dM=M1,ddM=r.D(M1)).items():
        w=group(r,y,x=1,l0=1,z1=1)
        for i in range(max(w),max(w)-3,-1):
            p=eval0(r,w[i],env)
            print(name,i,sy.factor(p.subs(d,4+4*V)),flush=True)
if __name__=='__main__':tail(*map(int,sys.argv[1:]))
