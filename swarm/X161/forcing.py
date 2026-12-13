from heads import *
R,S,A,U,t=s.symbols('R S A U t')
def linear(raw):
    f={k:s.expand(y.subs({x:1,p:1-R+t*A,u:S*t*A,v:S**2*t*A,h:-R+t*(A+S*U),H[1]:S*t*(A+S*U),H[2]:S**2*t*(A+S*U),g:g*(1+2*t*U)})) for k,y in raw.items()}
    m=s.Matrix([[f[k].coeff(t,1).coeff(a) for a in (A,U)] for k in 'QCMN'])
    E0=solve(f['Q'].coeff(t,0),E)
    return m.subs(E,E0),E0
scales=dict(Q=2,C=3,M=2,N=4)
def column(src):
    r,F=src
    env=jets(Y)
    env.update(a=i*n,b=-n)
    w=dict(k=1,L=-1)
    w.update({'T'+str(j):1 for j in range(10)})
    answer=[]
    for name,f in F.items():
        osc=delta(r,f,'a b')
        lin=group(r,osc,dict(a=1,b=1))[1]
        v0=group(r,lin,w)
        scale=(i*n)**(3 if name=='N' else 2)
        a1=s.expand(convert(r,v0.get(scales[name]-1,r.z),env)/scale)
        assert not a1.subs(x,1).expand()
        a2=s.expand(convert(r,v0[scales[name]-2],env)/scale)
        at0={x:1,p:1-R,h:-R,u:0,v:0,H[1]:0,H[2]:0}
        c=s.cancel((a2+2*Y/(n*(2-R))*a1.diff(x)).subs(at0))
        if name=='C':c=s.cancel(c/Y)
        c=s.factor(c.subs(Y**2,g))
        print('direct',name,'a1',s.factor(a1),'a2',s.factor(a2.subs(at0)),'combined',c)
        answer.append(c)
    return s.Matrix(answer)
def go(src):
    raw=norm(*src,2)
    mat,e=linear(raw)
    col=column(src)
    M=mat.row_join(col).subs(E,e).subs(S,2*R-1)
    for rr,gg in [(s.Rational(2,3),-1),(s.Rational(7,16),s.Rational(1,32)),(s.Rational(1,2),0),(1,0),(1,g)]:
        m=M.subs({R:rr,g:gg})
        print('case',rr,gg,m.applyfunc(s.factor))
        if gg:
            for j in (2,3): print('det',j,s.factor(m[[0,1,j],:].det()))
        else:
            for j in (2,3): print('det',j,s.factor(m[[0,j],[0,2]].det()))
if __name__=='__main__':
    try:go(build())
    except Exception:traceback.print_exc();raise SystemExit(3)
