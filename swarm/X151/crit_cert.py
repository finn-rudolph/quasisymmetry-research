"""Critical squared amplitude c-K/4, exact checks for Theorem M."""
from crit_ext import *
from crit_linear import ration
from speed import raw
from reduced import reduce,step
def exp0():
    r,rows=raw(3)
    F=reduce(r,rows)
    F['M']=step(r,F)
    return r,F
def compact(r,F):
    g=r.g
    T,m,ki,k,n,c,x,p,w,d,f,B,I=(g[i] for i in 'T m ki k nu c x p w d f b11 I2'.split())
    h=ki**2
    K=k**2
    b0=g['b20']
    pp=1-2*b0-(2*d+f)/3
    A=(d-3)*x*x+6*n*x*B+n*n*(f+fmpq(3,2))
    Z=K*A+4*x*((I*I-c)*p+3*B*T)+n*((3-4*d)*T+(1-4*c*h)*w)
    E=2*n*n*(c-I*I)+6*n*I-2*pp + h*(4*n*(I*I-3*c)*T-12*n*B*p+n*n*(d-4)-8*n*c*I)+8*h*h*n*n*c
    assert r.red((Z+E-3*F['Q'])*k**8)==0
    print("compact Q passed",flush=True)
    g=r.g
    # grouped weights yield uniform bounds including x large
    ans={}
    for key in ('C','M'):
        z={}
        for term in F[key].to_dict():
            e=lambda s:int(term[r.idx[s]])
            b=e('k')-e('ki')-2*e('m')+e('p')+e('T')
            a=tuple(e(i) for i in ('w','w1','w2','x'))
            z[a]=max(z.get(a,-100),b)
        print("bounds",key,sorted(z.items()),flush=True)
        ans[key]=z
    assert ans['C']=={(0,0,0,0):5,(0,0,0,1):4,(0,0,0,2):3,(0,0,1,0):2,
                      (0,1,0,0):3,(0,1,0,1):2,(1,0,0,0):4,(1,0,0,1):3,(1,0,0,2):2,(2,0,0,0):3}
    # M for x bounded and a>1: target 3a+1, W1 at a+1, W2 at 2a+1.
    # For divergent x and a=2+2b, s=max(1,b), W1 at a+s, W2 at 2a+1.
    for (i,j,l,t),v in ans['M'].items():
        lead=(i,j,l,t) in ((1,0,1,0),(3,0,0,0))
        h=i+j+2*l
        assert (h==3) == lead
        assert v+h+j+l<=4
        assert v+2*h+j+l<=7 and v+4*h+t+j+l<=13
        assert 2*h+t+j<=6
    assert F["C"].derivative(r.idx["w2"])==K/4-c
    assert F["C"].derivative(r.idx["w"]).derivative(r.idx["w"])/2==-3*T*K/4+2*T*c-ki**2*n*c+n/4
    C2=F["M"].derivative(r.idx['w2'])
    assert C2==w*(4*ki**2*c-1)
    assert F["M"].derivative(r.idx["w"]).derivative(r.idx["w"]).derivative(r.idx["w"])/6==2*T-4*T*ki**2*c-2*ki**4*n*c+ki**2*n/2
    print("angular jet checks passed",flush=True)
def faces(r,F):
    env=dict(m=-4,ki=1,k=1,nu=n,ni=1/n)
    C,M=None,None
    for key in ('C','M'):
        grp=group(r,F[key],T=1,k=1,ki=-1,p=1,m=-2,x=(key=='C')*1,w=1,w1=2,w2=3)
        assert max(grp)==(5 if key=='C' else 4)
        z=coeff(r,grp[max(grp)],env)
        print(key,z,flush=True)
        if key=='C':C=z
        else:M=z
    return C,M
def conic(C,M):
    C=C.subs(x,0)
    assert C.diff(w2)==rat0(1,4)
    Z=red(-4*C+w2)
    def D0(h):
        return red(-w*T*h.diff(p)+w*p*h.diff(T)+(w1-p*w)*h.diff(w)+(Z-2*p*w1)*h.diff(w1))
    h=red(M.subs(w2,Z))
    a=sy.Symbol("a")
    H=[]
    for j in range(5):
        e=red(h.subs(w1,p*a))
        assert sy.expand(e-p**(j%2)*e.subs(p,1))==0
        H.append(e.subs(p,1))
        if j<4:h=D0(h)
    basis=sy.groebner(H,a,w,order='lex',domain=sy.QQ.frac_field(T))
    print("basis",[sy.factor(t) for t in basis],flush=True)
    assert len(basis)==2 and sy.expand(basis[0]-3*T-a-3*w)==0 and sy.expand(basis[1]-(T+w)*(3*T+w))==0
    for v,target in ((-1,-20),(-3,-10)):
        j1=(2+v)*p
        j2=(2+v)*(3*p**2-v*T**2)+v*(1+v)*(p**2-T**2)
        gap=red(16*(C.diff(w)+j1*C.diff(w1)+j2*C.diff(w2)).subs(w,v*T))
        print("intermediate fractional weight",v,gap,flush=True)
        assert gap.subs(T,0)==target
def linear(C):
    C=C.subs(d,3)
    for Y,H in [(D/p,(2*D-p**2)/T),(x,9*T)]:
        def du(h):
            return -H*T*h.diff(p)+H*p*h.diff(T)+Y*(2*Y-p)*h.diff(x)
        e=du(H)+(p-Y)*H
        z=du(e)+2*(p-Y)*e
        q=ration(C.subs({w:H,x:Y,w1:e,w2:z},simultaneous=True))
        print('linear',q,flush=True)
        if Y==x:
            q1=ration(du(q))
            result=sy.factor(sy.resultant(sy.fraction(q)[0],sy.fraction(q1)[0],x))
            print('linear resultant',result,flush=True)
            assert ration(result)!=0
        else:
            A,H0=sy.fraction(q)
            assert H0.free_symbols<={p,T} and sy.Poly(A,p).LC().is_number
def special(r,F):
    g=r.g
    sub=dict(b11=0,c=g['I2']**2,d=3)
    h=subst(r,angular(r,F),**sub)
    q=subst(r,r.D(h),**sub,w=h)
    v=subst(r,r.D(q),**sub,w=h)
    Z=subst(r,F['C'],**sub,w=h,w1=q,w2=v)
    for F0,fixed in [(Z,False),(subst(r,Z,f=fmpq(-3,2)),True)]:
        roots=[]
        for i,e in sorted(group(r,F0,x=1).items()):
            group0=group(r,e,k=1,ki=-1,p=1,T=1,m=-2)
            j=max(group0)
            a=red(coeff(r,group0[j],dict(m=-4,ki=1,k=1,nu=n,ni=1/n,x=1)))
            print("special",fixed,i,j,sy.factor(a),flush=True)
            roots.append((j,a))
        if fixed:
            assert [j for j,a in roots]==[5,4,3]
            assert red(sum(a*x**i for i,(j,a) in enumerate(roots))-3*T*(880*p**2-172*p*x+3*x**2+90)/4)==0
        else:
            assert [j for j,a in roots]==[7,5,4]
            assert sy.expand(roots[0][1]+7*T*n**2*(2*f+3)**2/8)==0
            assert sy.expand(roots[2][1]+9*n*(2*f+3)/16)==0
def check(src):
    r,F=load_free(src)
    compact(r,F)
    C,M=faces(r,F)
    conic(C,M)
    linear(C)
    special(r,F)
    print("critical checks passed",flush=True)
rat0=sy.Rational
if __name__=='__main__':check(exp0())
