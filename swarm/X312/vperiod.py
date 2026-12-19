"""Rigidity using the three second and third disk equations in a
periodic neighborhood of the even transverse circle with K=2.
"""
import traceback
import sys
import sympy as sp

from swarm.X312.vcircle import rankone,solve,l,e,B,C,N,H40,H04,H22,P,P1,A1,U,S
W,D,M=sp.symbols('W D M')
keys=((2,0),(3,0),(3,2))


def system():
    r,m=rankone("V",top=3,extra="l U S W D B C z0")
    L,u,s,w,d,b,c,Z=r.get('l U S W D B C z0')
    eq=m.run()
    raw=r.run()
    Q=eq[2,0]
    assert Q==raw[2,0]
    # Difference from the raw rows on all V jets.
    for k in keys[1:]:
        v=raw[k]-eq[k]
        co=[]
        for j in (4,3):
            f,rem=divmod(r.diff(v,"p"+str(j)),r.g["p0"])
            assert not rem
            g=f/8
            co.append(g)
            v=r.red(v-r.D(r.D(Q) if j==4 else Q)*g)
        dep=max(v.degrees()[r.idx['r']],2)
        q,rem=divmod(r.red(v*r.K**dep),r.red(Q*r.K**2))
        assert not rem
        co.append(r.red(q*r.r**(dep-2)))
        assert v==r.red(co[-1]*Q)
        print(k,"coefficients on D2 Q, D Q, Q",*co,sep="\n")
    one,zero=r.one,r.zero
    # Invertibility of the differential system at the circle.
    p,t=r.get("p0 t0")
    J=r.sub(r.diff(eq[2,0],'t2'),K=2,r=one/2,p0=0,t0=one/4)
    T=r.sub(r.diff(eq[3,2],'p3'),K=2,r=one/2,p0=0,t0=one/4)
    assert J and T and not r.sub(r.diff(eq[2,0],'p2'),p0=0,t0=one/4)
    assert not r.sub(r.diff(eq[3,2],'t3'),p0=0,t0=one/4)
    print("order pivots",J,T)
    env=dict(K=2*(1+b*Z+u*Z**2+w*Z**3),r=(1-b*Z+(b*b-u)*Z**2+(2*b*u-b**3-w)*Z**3)/2,
             X=L*(c*Z+s*Z**2+d*Z**3),I=one/4,H31=zero,d=zero,j=zero,H13=zero)
    for a in range(7):
        env['p'+str(a)]=L**(a+1)*((c+b/2)*Z+2**a*(s+u-b*b/2)*Z**2+
                                      3**a*(d+(3*w-3*u*b+b**3)/2)*Z**3)
        env['t'+str(a)]=((zero if a else one/4)+L**a*((L*L*c-b/4)*Z+
            2**a*(L*L*(2*s+b*c-c*c)+(b*b-u)/4)*Z**2+
            3**a*(L*L*(3*d+2*b*s+u*c-2*c*s-b*c*c)+(2*b*u-b**3-w)/4)*Z**3))
    names={q:sp.Symbol(q) for q in r.names}
    r.rules.insert(0,Z**4)
    # Verify both kinematic equations modulo Z^4.
    def diff(f): return r.red(r.diff(f,'z0')*L*Z)
    for a in ("K","r","X"):
        assert not r.red(r.sub(r.der[a],**env)-diff(env[a]))
    for a in ("p","t"):
        for i in range(6):
            assert not r.red(diff(env[a+str(i)])-env[a+str(i+1)])
    out={}
    for (i,j),h in eq.items():
        y=r.sub(h,**env)
        for t in range(4):
            f=sp.sympify(str(r.coeff(y,z0=t)),locals=names)
            f=sp.expand(f).subs(l**2,-2*N)
            assert not f.has(l)
            out[i,j,t]=f
    for k,x in zip(keys,(P,H22,A1)):
        c,t=solve(out,(*k,0),x)
        assert not c.free_symbols
    return [sp.Matrix([out[i,j,a] for i,j in keys]) for a in range(1,4)]


def unisolvent(X,Y):
    # Two distinct frequency parameters cannot have both shape coefficients equal.
    eq=[sp.cancel((v-v.subs(N,M))/(N-M)).as_numer_denom()[0] for v in (X,Y)]
    res=sp.resultant(*eq,e)
    c,parts=sp.factor_list(res,M,N)
    print("coincident-pair resultant",c)
    assert c
    h,t=sp.symbols('h t')
    for f,k in parts:
        d=sp.Poly(f,M,N).total_degree()
        if d<7:
            g=sp.Poly(f.subs({M:1+h,N:1+t}),h,t)
            print("positive",f,"power",k)
            assert g.TC()>0 and min(g.coeffs())>0
        else:
            assert d==7
            c=sp.lambdify([M,N],f,"math")
            sq={j*j%32 for j in range(32)}
            values=sorted({c(r,s)%32 for r in sq for s in sq})
            print("degree",d,"values on squares modulo 32",values)
            assert 0 not in values


def check_integer(f,g,label):
    R=sp.resultant(f,g,e)
    assert R
    print(label,"resultant in N, degree",sp.degree(R,N))
    h=sp.Symbol("h")
    for j in range(8):
        s=sp.Poly(R,N).shift(1+j*j)
        if min(s.all_coeffs())>0 or max(s.all_coeffs())<0:
            print("constant sign from",1+j*j)
            return
        assert R.subs(N,(j+1)**2)
    print("long interval",sp.factor_list(R,N)[1][-1][0])
    raise ValueError('check finite roots')


def run():
    v1,v2,v3=system()
    print("Two generators agree on Q and all its derivatives.")
    b=8*N*(-N+e-2)
    c=-(7*N+e-4)/2
    assert sp.cancel(v1[0]-B*c+C*b)==0
    q=v1.subs({B:b,C:c}).applyfunc(sp.expand)
    m,r=sp.linear_eq_to_matrix(q[1:],H40,H04)
    assert not sp.cancel(
            m.det()+9216*N**2*(e-9*N)*(e-N-2))
    print("exceptional values")
    for i,ev,expected in [(1,9*N,-4*N*(4*N-1)*(257*N**2-146*N+24)),
                           (2,N+2,3*N*(N+2)*(4*N-1))]:
        a=sp.factor(q[i].subs(e,ev))
        print(ev,a)
        assert sp.cancel(a-expected)==0
    x,y=map(sp.factor,m.inv()*r)
    print("H40",x)
    print("H04",y)
    unisolvent(x,y)
    # Substitute H40,H04 on each coefficient, without mixing the free harmonics.
    def subst(f):
        p=sp.Poly(f,H40,H04)
        assert p.total_degree()<=1
        z=p.nth(0,0)+p.nth(0,1)*y+p.nth(1,0)*x
        return sp.cancel(z.subs({B:b,C:c}))
    lin2,inh2=sp.linear_eq_to_matrix(v2,U,S)
    lin3,inh3=sp.linear_eq_to_matrix(v3,W,D)
    lin2,inh2,lin3,inh3=[m.applyfunc(subst) for m in (lin2,inh2,lin3,inh3)]
    def det(m):
        return sp.factor(m.det(method="domain-ge"))
    Y=det(lin2.row_join(inh2))
    Y=sp.cancel(-Y*4*(e-9*N)**2*(e-N-2)/(3*N**3))
    print("degree of Y in e",sp.degree(Y,e))
    assert sp.degree(Y,e)==9
    Delta=det(lin2[:2,:])
    print("second harmonic minor",Delta)
    check_integer(Y,Delta.as_numer_denom()[0],"singular minor")
    s=det(lin2[:2,0].row_join(inh2[:2,:]))
    u=det(inh2[:2,:].row_join(lin2[:2,1]))
    aa=det(lin3.row_join(inh3))
    p=sp.Poly(aa,U,S)
    assert p.total_degree()==1
    print("third harmonic terms",*[len(sp.Poly(c.as_numer_denom()[0],N,e).terms())
                                   for c in p.coeffs()])
    F=sp.cancel(p.nth(0,0)*Delta+p.nth(1,0)*u+p.nth(0,1)*s)
    f,g=F.as_numer_denom()
    print("third harmonic consistency degree",sp.degree(f,e),"denominator",sp.factor(g))
    check_integer(Y,f,"third harmonic")
    print("All consistency and exceptional tests pass.")


if __name__=="__main__":
    try: run()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
