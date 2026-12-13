"""Puiseux tests for bounded X,L at k=infinity. Unreplaced p,T jets."""
from vweight import wt,at
from vrows import source,group,sub
from zero_norm import coeff
import sympy as s
from fractions import Fraction as rat
Y,Z,X,L,a,c,l,u=s.symbols('Y Z X L a c l u')
def env(pp=X+Y,tt=Z,n=L,dp=a,dt=c,dx=X,factor=Y):
    d=dict(x=dx,k=1,ki=1)
    for j in range(8):
        d[f'P{j}']=pp
        d[f'T{j}']=tt
        pp*=factor*(dp+j*n)
        tt*=factor*(dt+j*n)
    return d
def check(r,F):
    R=r.red(F['C']-3*r.g['T0']*F['Q']/2)
    def edge(rows,vs,wtfn,maxfn,en):
        z=[r.zero for j in rows]
        for v in vs:
            w=wtfn(*v)
            b=maxfn(*v)
            for j,(k,f) in enumerate(rows.items()):
                top=at(r,f,w)[0]
                assert top<=b[j],(k,v,top,b[j])
        den=len(vs)
        arg=[rat(sum(t),den) for t in zip(*vs)]
        w,b=wtfn(*arg),maxfn(*arg)
        for j,(k,f) in enumerate(rows.items()):
            raw=group(r,f,**w).get(b[j],r.zero)
            z[j]=s.factor(coeff(r,raw,en))
        return z
    # 1<c<=2 and (c-2)/2<=e<=0
    qc={k:F[k] for k in ['Q','C']}
    om=(0,1); hm=(-rat(1,2),1); tt=(0,2)
    top=lambda e,t:(2*e+2*t,2*e+3*t)
    q,h=edge(qc,[hm,tt],wt,top,env(X+Y,X*(a*Y-X)/2,a,a,2*a+2))
    print('1<c, matched',q,h,flush=True)
    q2,h2=edge(qc,[tt],wt,top,env(X+Y,-X**2/2,0,0,2))
    assert not s.expand(q2-q.subs(a,0)) and not s.expand(h2-h.subs(a,0))
    for v in [[hm,tt,om],[om,tt]]:
        E=env(X+Y,Z,a,a,c)
        q,h=edge(qc,v,wt,top,E)
        print('1<c, interior, X dominant',s.factor(3*q.subs(X,a*Y)))
        print('1<c, interior, L dominant',s.factor(3*q.subs(X,0)))
    d=rat(8,7)
    for v in [[(1,),(d,)],[(d,),(rat(6,5),)],[(d,)]]:
        z=edge({'R':R},v,lambda t:wt(2-2*t,t,x=3*t-4),
               lambda t:[max(6-3*t,4*t-2)],env(Y,Z,2-2*c,2-2*c,c,2*Z/(Y*(3*c-4))))
        print('R',v,s.factor(z[0]))
    # c<=1, closed polygon. c=0 includes bounded T.
    mm=(-1,0); oo=(0,0)
    small={k:F[k] for k in 'QM'}
    for v in [[mm,hm,om,oo],[mm,oo],[hm,om],[mm,hm],[hm]]:
        q,m=edge(small,v,wt,lambda e,t:[2+2*e,2],env(X+Y,Z,a,a,c))
        print('small',v,'Q',q if len(str(q))<190 else '-', 'M',m)
    for v in [[om,oo],[om],[oo]]:
        E=env(Y,Z,0,0,c,0)
        if v==[om]:E=env(Y,Z,0,0,1,0)
        q,h=edge(qc,v,wt,lambda e,t:[2,2+t],E)
        print('stationary',v,'C',h)
    n=edge({'N':F['N']},[oo],wt,lambda e,t:[4],env(Y,Z,0,0,0,0))[0]
    print('stationary N',n)
    b,H=s.symbols('b20 c30')
    # Downward ray starts at e=-1,c=0. All jet weights can only decrease.
    h,m=edge({k:F[k] for k in 'CM'},[mm],wt,lambda e,t:[2,2],env())
    assert not s.expand(h-(3*H-b)/2) and m==6*s.Symbol('j4')
    print('bounded spin and e<=-1',h,m)
    m0={k:F[k].subs(dict(j4=0)) for k in 'CM'}
    v=s.Symbol('v')
    def normalized(rows,vs,fn,deg,spin=c):
        # Keep X_* free, and check the only factors removed explicitly.
        z=edge(rows,vs,wt,fn,env(X*(1+v),Z,1/v,1/v,spin,X,X*v))
        norm=[s.factor(t/X**k) for t,k in zip(z,deg)]
        assert all(X not in t.free_symbols for t in norm),norm
        return norm
    for vs in [[mm,hm,oo],[mm,oo]]:
        z=normalized(m0,vs,lambda e,t:[2,2+2*e],(0,2))
        u=s.factor(z[1].subs(H,b/3).subs(b,-v-s.S.Half))
        assert not s.expand(z[0]-(3*H-b)/2) and not s.expand(u-3*(v+1)*(3*v+2))
        print('C,M',vs,z[0],u)
    for vs in [[hm,oo,om],[hm,oo]]:
        m,n=normalized({k:F[k].subs(dict(j4=0)) for k in 'MN'},vs,lambda e,t:[2+2*e,4+3*e],(2,3))
        u=s.factor((n+2*m/15).subs(b,-v-s.S.Half))
        assert not s.expand(u-2*(v+1)**2*(4*v+1)/15)
        print('M,N',vs,u)
    C=edge({'C':F['C']},[mm,hm],wt,lambda e,t:[2],env())[0]
    print('C matched',C)
    # e in (-1/2,0), c=1
    v0={k:F[k].subs(dict(j4=0)) for k in 'QCMN'}
    q,h,m,n=normalized(v0,[hm,om],lambda e,t:[2+2*e,3+2*e,2+2*e,4+3*e],(2,2,2,3),1)
    print('terminal Q,C',q,h)
    b0=-s.S.Half-v-(1+4*v)*Z**2
    assert not s.expand(q.subs(b,b0))
    g=(6+14*v+9*v**2)/(6+10*v)
    assert not s.cancel((h/Z).subs(b,b0).subs(Z**2,g))
    val=s.factor(s.expand((n+2*m/15).subs(b,b0)).subs(Z**2,g))
    print('terminal combination',val)
    assert not any(k!=v for k in val.free_symbols)
    assert all(k>0 for k in s.Poly(-s.fraction(val)[0].subs(v,-2-v),v).all_coeffs()[:-1])
    h=edge({'C':F['C']},[hm,om],wt,lambda e,t:[3+2*e],env(Y,Z,a,a,1,0))[0]
    print('C, L dominant',h)
    print('BOUNDS_PASS')
if __name__=='__main__':check(*source())
