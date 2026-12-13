from infty_series import *
from mix_profile import fbase,lbase
from sympy import Rational as rat
from contextlib import redirect_stdout
import io
W,E,C,R,F,Z,d,j2,n,I,t,b,c=sy.symbols("W E C R F Z d j2 nu I2 t b20 c12")
def profiles(src,m=None):
    if m is None:m=fbase(src)
    for j in [0,1]:
        fast,cf,kf=m
        tilt,cl,n2,d0=lbase(src,j)
        sub={d:d0,I:W/n,t:F/n,j2:R*n,c:(C-3*b)/4}
        rows=[sy.factor(h.subs(sub)) for h in [fast-tilt,cf,kf,cl.subs(t,Z/n)]]
        A,a=sy.linear_eq_to_matrix(rows,[R,C,F,Z])
        det=sy.factor(A.det())
        assert det and det.free_symbols<={n} and len(sy.Add.make_args(det))==1
        soln={i:sy.factor(v) for i,v in zip([R,C,F,Z],A.inv()*a)}
        assert all(v.free_symbols<={W} for v in soln.values())
        h2=sy.factor(n2.subs({t:Z/n,I:W/n}).subs(soln))
        soln[E]=sy.factor((d0-7)/12)
        soln[d]=d0
        soln[n]=sy.factor(n**4-4*n**3*(h2*n**2)/(sy.cancel(h2*n**2)).diff(n))
        assert soln[n].free_symbols<={W}
        print("profiles",j,soln,flush=True)
        yield soln
def embed(r,y):
    y=sy.sympify(y)
    assert y.free_symbols<={W},y
    p=sy.Poly(y,W,domain=sy.QQ)
    return sum((r.g['W']**i*fmpq(int(u.p),int(u.q)) for (i,),u in p.terms()),r.zero)
def syexpr(r,p,V,part=None):
    terms={}
    for mon,a in p.to_dict().items():
        h=int(mon[r.idx["nu"]]-mon[r.idx["ni"]])
        i,j=divmod(h,4)
        arg=sy.Rational(int(a.p),int(a.q))
        for k,x in zip(r.names,mon):
            if x and k not in ('nu','ni'):arg*=sy.Symbol(k)**int(x)
        terms[i,j]=terms.get((i,j),0)+arg
    assert len(set(j for i,j in terms))<=1
    return sy.factor(sum(h*V**i for (i,j),h in terms.items()))
def lift(src,j,ps,depth=5):
    r=Infinity(j,3,src)
    g=r.g
    s={k:embed(r,v) for k,v in ps.items()}
    r.replace(dict(b11=r.zero,b02=g['b20']+s[E],c12=(s[C]-3*g['b20'])/4,I2=g['W']*g['ni'],j2=s[R]*g['nu']))
    with redirect_stdout(io.StringIO()):r.norm()
    out={}
    for k in range(1,depth+1):
        y=r.step(k,0)
        if k==1:
            assert not any(y.values())
            assert r.U[1]==r.red(s[Z]*g['ni'])
        if k==2:
            p=r.pivot(y['M'],'I4')
            r.replace(dict(I4=p))
            y=r.plug(y,dict(I4=p))
        if k==3:
            p=r.pivot(y['C43'],'e13')
            r.replace(dict(e13=p))
            y=r.plug(y,dict(e13=p))
        if k==5:
            p=r.pivot(y['C42'],'e31')
            r.replace(dict(e31=p))
            y=r.plug(y,dict(e31=p))
        for name,f in y.items():
            if not f:continue
            h=syexpr(r,f,ps[n])
            if k<4:assert not h
            if h:
                powers=[(str(u),sy.degree(h.as_numer_denom()[0],u)) for u in sorted(h.free_symbols,key=str)]
                print(k,name,len(str(h)),powers,str(h)[:280],flush=True)
                out[k,name]=h
    return r,out
def test(src=None,N=5):
    if src is None:src=load(3)
    for j,ps in enumerate(profiles(src)):
        a,eq=lift(src,j,ps,N)
        q=eq[4,'Q4'].as_numer_denom()[0]
        print("q",sy.factor(q),flush=True)
        u=eq[4,'M'].as_numer_denom()[0]
        if not j:
            assert q.is_number and q
            continue
        assert q.diff(b).is_number and q.diff(b)
        v0=sy.factor(b-q/q.diff(b))
        A=sy.factor(u.subs(b,v0))
        print("constraint",A,flush=True)
        print("intervals",[(float(a),float(ps[n].subs(W,a))) for (a,b0),m in sy.intervals(A,eps=rat(1,10**10))],flush=True)
        z0=sy.Symbol('e04')
        L,h=eq[4,"C42"],eq[4,"C43"]
        p=sy.factor((L*h.diff(z0)-h*L.diff(z0)).subs(b,v0))
        print('C42 N',p,'gcd',sy.factor(sy.gcd(A,p.as_numer_denom()[0])),flush=True)
        assert p.free_symbols<={W} and sy.degree(p.as_numer_denom()[0],W)==3
        assert sy.degree(A,W)==3 and sy.gcd(A,p.as_numer_denom()[0])==1
if __name__=='__main__':
    import sys
    test(N=int(sys.argv[1]) if len(sys.argv)>1 else 5)
