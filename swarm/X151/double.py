from top_inf import load
from zero_norm import coeff,sy
from jet import group
from flint import fmpq
from infty_series import YS
def oncurve(a,F,Y):
    g=a.g
    n,ni,h,k,x,t,I=[g[s] for s in "nu ni ki k x T10 I2".split()]
    h=h**2
    T=t+2*n*h
    m=Y*k**2-n**2-n*t*h-n**2*h**2
    a.derivatives.update(k=x*k,ki=-x*a.ki,x=x**2+n**2+2*n*t*h+3*n*n*h**2,T10=a.zero)
    e=x**2-m
    assert a.red(a.D(e)-2*x*e)==0
    sub=dict(g)
    sub.update(b11=a.zero,c03=g['c21'],pp=2-4*g["b20"]+2*g["b02"]-8-80*Y)
    P=2*x
    for i in range(9):
        sub[f"P{i}"]=P
        sub[f"T{i}"]=T
        P=a.D(P)
        T=a.D(T)
    out={}
    for name,f in F.items():
        if name=="H":continue
        z=a.red(f.compose(*[sub[j] for j in a.names]))
        pieces={0:a.zero,1:a.zero}
        for j,q in group(a,z,x=1).items():
            u,r=divmod(q,x**j)
            assert not r
            pieces[j%2]+=a.red(u*m**(j//2))
        for odd,z in pieces.items():
            for deg,u in group(a,z,k=1,ki=-1).items():
                out[name,odd,deg]=u.subs(dict(k=1,ki=1))
    return out
def explicit(j=0,rows=1):
    a,F=load(rows)
    w=oncurve(a,F,YS[j])
    i,t,n,h=sy.symbols("i t n h")
    env=dict(nu=n,ni=1/n,I2=n*i,T10=n*t)
    result={}
    for key,h0 in w.items():
        p=coeff(a,h0,env)
        if not p:continue
        result[key]=p
        print(key,len(h0),p if len(str(p))<450 else str(p)[:200]+"...",flush=True)
    return result
if __name__=='__main__':
    import sys
    explicit(*map(int,sys.argv[1:]))
