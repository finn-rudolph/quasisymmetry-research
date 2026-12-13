from tilt_pure import *
t,x,f=sy.symbols("t x F4")
s=5-2*t-4*u
def kill(z,show=False):
    z=sy.factor(z)
    fac=z.as_numer_denom()[0]
    coef,factors=sy.factor_list(fac)
    q=sy.S.One
    for g,j in factors:
        if g in [u,s,-s,t-2,2-t]:continue
        q*=g**j
    return sy.factor(q) if fac else sy.S.Zero
def pull(source=None,verbose=1):
    rr=rows(source)
    y={}
    for k,p in rr.items():
        q=kill(p.subs(a,(4-2*t)/u))
        y[k]=q
        if verbose:print(k,len(str(q)),{str(h) for h in q.free_symbols},str(q)[:150],flush=True)
    su={}
    def solve(tag,key):
        q=sy.factor(y[tag].subs(su))
        p=sy.factor(key-q/q.diff(key))
        assert key not in p.free_symbols
        print("solve",tag,key,sy.factor(q.diff(key)),len(str(p)),str(p)[:230],flush=True)
        su[key]=p
    solve(('Q',-1),E)
    solve(('Q',0),B)
    order=[('Q',1),('C',1),('M',3)]
    y['N2']=4869865*i**2+54587950*i*t+49718085*t**2+(-119200180*E+168973014)*s
    def after(k):
        z=kill(y[k].subs(su,simultaneous=True))
        print('after',k,len(str(z)),z if len(str(z))<390 else str(z)[:180],flush=True)
        return z
    out={k:after(k) for k in ['N2']+order}
    return su,y,out
if __name__=='__main__':pull()
