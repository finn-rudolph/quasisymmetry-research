"""Exact elimination after the matched corner substitution."""
import sympy as s
from __main__ import Row,leading,Y,X,ssum,cast_expr,emit,beat
from reduce import evaluate
u,W,e,h,v=s.symbols('u W h_e h_H22 h_H32')
def raw():
    r,rs,vs,cs=evaluate()
    return r,{k:r.sub(vs[k],H40=0,H50=0) for k in ['R40','R42']}

def projection(r,f,b,a,m):
    # Keep Y/X free under the name u.
    wt=dict(K=2,r=-2,X=b)
    cs=dict(K=1,r=1,X=1)
    for tag,y,c in [('p',1+u,b),('t',(b*u-1)/2,2+2*b)]:
        w=1 if tag=='p' else 2
        for i in range(7):
            wt[tag+str(i)]=c+i*b
            cs[tag+str(i)]=y*X**(i+w)
            y*=u*(c+i*b)
    cs['X']=X
    terms=[]
    for n,t in f.terms():
        d=sum(wt.get(name,0)*int(i) for name,i in zip(r.names,n) if i)
        assert d<=a
        if d==a:
            a0=s.Rational(str(t))
            for name,i in zip(r.names,n):
                if i:a0*=cs.get(name,s.Symbol('h_'+name))**int(i)
            terms.append(a0)
    p=s.expand(sum(terms)/X**m).subs(X**4,W)
    assert X not in p.free_symbols
    return p
def get(b):
    d={}
    for name,m,a in zip('QCMN',[2,0,2,3],[2+2*b,2,2+2*b,4+3*b]):
        row=Row(name)
        f=leading(row,[2,b,b,b,2+2*b],(X,X*u,X*(1+u),X**2*(b*u-1)/2),a)
        d[name]=s.expand(f/X**m).subs(X**4,W)
    r,o=raw()
    for k,m,a in zip(o,[2,0],[2+2*b,2]):
        d[k]=projection(r,o[k],b,a,m)
    return d
def stats(f):
    return (len(s.Add.make_args(f.expand())),*(s.degree(f,i) for i in (W,u,h,e,v)))
def clear(f,x,a,b,n=None):
    p=s.Poly(f,x)
    d=n if n is not None else p.degree()
    return sum(y*a**i*b**(d-i) for (i,),y in p.terms()).expand()
def proj():
    d=get(-s.S.Half)
    for k,f in d.items():print(k,stats(f),f.free_symbols)
    q,c,m,n,r,t=d.values()
    print('q',q,'c',c,'dep',r.diff(v),t.diff(v))
    a,b=-q.subs(e,0),q.diff(e)
    he=-c.subs(h,0)/c.diff(h)
    rr=(r-r.diff(v)*t/t.diff(v)).expand()
    print('r',stats(rr))
    fs=[f.subs(h,he).expand() for f in [m,n,rr]]
    print([stats(f) for f in fs])
    polys=[s.Poly(clear(f,e,a,b),W,u).clear_denoms()[1].primitive()[1].as_expr() for f in fs]
    print('projected',[stats(f) for f in polys])
    M,N,H=polys
    for k,p in zip('MNH',polys):
        print(k,'top',s.factor(p.coeff(W,s.degree(p,W))))
        print(k,'low',s.factor(p.coeff(W,0)))
    L=(N*M.coeff(W,2)-M*N.coeff(W,2)).expand()
    print('L',s.factor(L))
    A,B=-L.coeff(W,0),L.coeff(W,1)
    P=s.factor(clear(M,W,A,B))
    T=s.factor(clear(N,W,A,B))
    print('gcd',s.factor(s.gcd(P,T)))
    D=s.gcd(P,T)
    HH=clear(H,W,A,B)
    print('HH',s.degree(HH,u),'HGCD',s.factor(s.gcd(D,HH)))
    for u0 in [-3,-2]:
        print('u',u0,s.groebner([f.subs(u,u0) for f in [q]+fs],e,W,order='grevlex',domain=s.QQ))
    return d

