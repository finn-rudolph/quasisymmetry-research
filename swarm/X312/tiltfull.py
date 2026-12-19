"""First normal jet of N/(G x^5) on H2 at arbitrary ell. Chart as in X153."""
from tilt import *
from flint import fmpq
from pole7 import build, signed
from verify_lifts import point
from collections import defaultdict


def make(q, r, f, full=True):
    assert q.family==2
    g=q.g
    t=lambda h:q.cut(q.red(h),q.N)
    d,y,K,c,m,j,u,v,a,b,s=[g[w] for w in "d y K c m J u v a b s".split()]
    z=d*y/12
    a+=z
    b=j*(b+z)
    v=-j*v
    lam=1+2*g['n']*c*v*m+g['n']**2*c**2*(1-m**2) if full else q.one
    jet={}
    for tag,sign in [('R',1),('q',-1)]:
        h=q.one
        for i in range(6):
            jet[tag+str(i)]=h
            if i<5:h=t(q.D(h)+(a+sign*j*b+i*lam)*h)
    bins=defaultdict(dict)
    for mon,C in f.to_dict().items():
        P={k:int(i) for k,i in zip(r.names,mon) if i}
        k=P.pop('k',0)-P.pop('ki',0)
        assert k%2==0
        L=k//2
        h=P.pop('x',0)
        P["n"]=P.pop("nu",0)
        w=[]
        p=0
        o=0
        for key in jet:
            r0=P.pop(key,0)
            h+=(1+int(key[1:]))*r0
            w.extend([key]*r0)
            p+=r0*int(key[0]=='R')
            o+=r0*int(key[0]=='q')
        if h>=6:
            E=7-h
            B=-L
            Y=0
            Z=0
            p-=1
            o-=1
        else:
            Y=max(1,L)
            B=Y-L
            Z=Y-1
            E=5-h-2*Z
        assert min([B,E,p,o])>=0
        if E+p+o+2*Z>q.N or not full and (B or E):
            continue
        assert set(P).issubset(q.names)
        tab=bins[(p,o,E,B,Y,Z,tuple(w))]
        key=tuple(P.get(k,0) for k in q.names)
        assert key not in tab
        tab[key]=C
    out=q.zero
    for (p,o,E,B,Y,Z,js),tab in bins.items():
        h=q.map(q.ctx.from_dict(tab),**q.pdict)
        h=t(h*(u+j*v)**p*(u-j*v)**o*c**E*m**B*y**Y*(u*u+v*v)**Z)
        for key in js:
            h=t(h*jet[key])
        out+=h
    out=q.red(out)
    # rewrite profile combination H as in n_end.py, harmless if c30 only multiplies order >= 2
    h=out.derivative(q.idx['c30'])
    return q.red(out+(q.combo-g['H'])*h/9)


def proj(q,f):
    M=q.matrix([f])
    A=q.matrix(list(q.iterate(4)))
    inv=A.subs({'m':0})[:,[0,1,2,3,5]].inv(method="DM")
    P=(M-M[:,[0,1,2,3,5]].subs({'m':0})*inv*A)
    return [sp.factor(z) for z in P]


def main():
    r,F=build()
    h,T=signed(r,dict(N=F["N"]))
    q=Normal()
    q.prepare(2,1,True)
    N=make(q,h,T["N"])
    o,a=shift(q,overlap(q))
    assert o==N.subs(dict(m=0,c=0))
    assert not q.parts(N).get(0,q.zero)
    print("first jet", len(N), flush=True)
    D=q.cut(q.D(N)+(2*a+5)*N,q.N)
    for n,f in [("N",N),("D",D)]:
        p=point(q,0)
        B=f.subs(dict(d=0,K=0,Pi=0))
        M=p.matrix([B])
        R=p.matrix([p.R.subs(dict(K=0,Pi=0))])
        print(n,"d=0 projected", [sp.factor(z) for z in M-M[0,0]/R[0,0]*R],flush=True)
        s=point(q,sp.Rational(-3,4))
        z=f.subs(dict(d=fmpq(-3,4),Pi=0))
        print(n,"odd projected",proj(s,z),flush=True)
    q=Normal()
    q.prepare(2,2,False)
    N=make(q,h,T['N'],False)
    o,a=shift(q,overlap(q))
    assert N==o,(len(N-o),str(N-o)[:500])
    print("PASS")
if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

