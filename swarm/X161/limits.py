from heads import *
import sympy as s

def high(src):
    f=norm(*src,4)
    da=solve(f['Q'],H[1])
    C0=f['C'].subs(H[1],da)
    dp=solve(f['M'].subs(H[1],da),u)
    D={x:x*x-1+2*z,h:da,p:dp,z:(h-2*p+2*x)*z}
    N0=f['N'].subs({H[2]:dot(da,D),v:dot(dp,D),H[1]:da,u:dp})
    eq=[s.expand(C0),s.expand(N0),dot(C0,D),dot(N0,D)]
    for a in [0,1]:
        G=s.groebner(eq,p,h,z,x,order='grevlex',domain=s.QQ)
        print('b>1 basis',list(G) if len(str(G))<500 else len(G),G.is_zero_dimensional)
        eq+= [dot(e,D) for e in eq[-2:]]
    print('b>1 fixed',s.groebner(eq[:2]+list(D.values()),p,h,z,x,domain=s.QQ))

def endpoint(src):
    raw=norm(*src,2)
    r,l=s.symbols('r l')
    f={k:s.factor(vv.subs({x:1,u:0,v:0,H[1]:0,H[2]:0,h:p-1+r})) for k,vv in raw.items()}
    print('frozen')
    for key,expr in f.items():print(key,expr)
    E0=solve(f['Q'],E)
    C0=solve(f['M'].subs(E,E0),C)
    print('solved',E0,C0)
    for key in 'CN':print(key,s.factor(f[key].subs(E,E0).subs(C,C0)))
    # p,g both growing. u/p tends to an exponent l
    f={k:s.expand(vv.subs({x:1,u:p*l,v:p*l**2,H[1]:p*l,H[2]:p*l**2,h:p-1+r})) for k,vv in raw.items()}
    print('large p,g')
    for k,f0 in f.items():
        for b1 in [2,1,0]:
            a=s.Poly(f0,g).nth(b1)
            if not a:continue
            a=s.Poly(a,p)
            print(k,b1,a.degree(),s.factor(a.LC()))

def small(src):
    f=norm(*src,1)
    dp=solve(f['Q'],u)
    D={p:dp,x:x*x-1}
    M=f['M']
    N=s.factor(f['N'].subs(v,dot(dp,D)).subs(u,dp))
    print('small',s.factor(N))
    print('small res',s.factor(s.resultant(M,N,p)))
if __name__=='__main__':
    try:
        src=build()
        high(src)
        endpoint(src)
        #small(src)
    except Exception:traceback.print_exc();raise SystemExit(3)
