from speed import raw,group
from flint import fmpq
from zero_norm import coeff,sy
def test():
    a,F=raw(3)
    g=a.g
    n,ni,h,k,x,t,y,I=[g[s] for s in "nu ni ki k x T10 T11 I2".split()]
    h=h**2
    T=t+2*n*h
    e=x**2-y*k**2+n**2+n*t*h+n**2*h**2
    # exact relation reduced separately
    a.derivatives.update(k=x*k,ki=-x*a.ki,x=x**2+n**2+2*n*t*h+3*n*n*h**2,T10=a.zero,T11=a.zero)
    assert a.red(a.D(e)-2*x*e)==0
    sub=dict(g)
    P=2*x
    for i in range(7):
        sub[f"P{i}"]=P
        sub[f"T{i}"]=T
        P=a.D(P)
        T=a.D(T)
    for name,f in F.items():
        if name=="H":continue
        z=a.red(f.compose(*[sub[j] for j in a.names]))
        z=a.red(sum((divmod(u,x**m)[0])*x**(m%2)*(x*x-e)**(m//2) for m,u in group(a,z,x=1).items()))
        z=z.subs(dict(b11=0,c21=0,c03=0))
        print("X",z.degrees()[a.idx["x"]])
        print(name,len(z),flush=True)
        for deg,u in group(a,z,k=1,ki=-1).items():
            print(deg,len(u),u if len(u)<18 else "...",flush=True)
if __name__=='__main__':test()
