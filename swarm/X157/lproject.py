"""Exact checks for lproject.md. Run with SW_MEM_GB=2 swarm/sw run X157 swarm/X157/lproject.py"""
import sys
sys.path.append('.')
from qslib import singular as sg
import sympy as s
from lcomb import Reduced

w,G,x,y,e,m,t,v,L,u,b,z,X,t0=s.symbols('w G x y e m t v L u b z X t0')
I=s.I
def convert(ring,p,**kwargs):
    env=dict(r=1/w,iG=1/G,K=w,ie=1/e,p0=x,t0=y,H04=v)
    env.update(kwargs)
    args=[env.get(k,s.Symbol(k)) for k in ring.names]
    out=0
    for mon,c in p.to_dict().items():
        term=s.Rational(str(c))
        for arg,d in zip(args,mon):
            if d:term*=arg**int(d)
        out+=term
    return s.expand(out)
def N(P):return P.applyfunc(lambda f:s.factor(s.cancel(f)))
def same(a,b):
    q=s.cancel(a-b)
    assert q==0,q
def polys(r):
    return [r.B,r.rel['C'],r.rel['D'],r.rel['b']]
def heads(r,vals,**wt):
    ans=[r.group(p,**wt) for p in polys(r)]
    assert [max(q) for q in ans]==vals
    return [q[k] for k,q in zip(vals,ans)]
def mlarge(r):
    p0=heads(r,[4,4,4,4],m=1,H=1,A=2)
    T,A=s.symbols('H A')
    same(convert(r,p0[0]),8*((A+w*e*m*T/2)**2+w**4*e**4*m**4/(64*G**2))/(3*w**2*e*G))
    q=[convert(r,p,m=1,H=t*w*e/(4*G),A=w**2*e**2*(I-t)/(8*G)) for p in p0]
    same(q[0],0)
    same(q[2].subs(t,I),-288*v*v*w/e)
    F=s.cancel(q[1]*192*G**4/(w**3*e**2*(t-I)))
    g=s.cancel(q[3]*96*G**4/(w*e*(t-I)))
    same(F-5*g,-4*G*e**2*w*(t-I)*(t**2*x+2*I*t*x-4*t*y+7*x+8*I*y))
    same(g.subs(w,0),-288*G**2*v)
    assert s.Poly(s.cancel(g),w).degree()==2
    print('bounded angle, largest shear checked')
def gb(eqs,vs,target):
    names=list(map(str,vs))
    code=sg.ring(0,names)+'\n'+sg.ideal(eqs,names)+'\noption(redSB);ideal gg=std(I);\n'
    for j,p in enumerate(target):
        code+='poly t'+str(j)+'='+sg.poly(p,names)+';\n'+sg.emit(str(j),'reduce(t'+str(j)+',gg)')+'\n'
    a=sg.run(code,timeout=40)
    if not a.ok:
        print(a.killed,a.error_lines)
        sys.exit(3)
    assert all(a.values[str(j)]=='0' for j in range(len(target))),a.values
    print('singular Q zero remainders',a.values)
def intrinsic(J):
    # Free variables L,u,b,z. Remove only the checked monomial factors.
    p=[]
    for j,f in enumerate(J):
        q=s.cancel(f/(I if j==2 else 1))
        num,den=s.fraction(q)
        h=s.Poly(num,L,u,b,z,G,e)
        gx,ex=h.degree(G),h.degree(e)
        f0=s.cancel(num/(G**gx*e**ex))
        assert f0.free_symbols<={L,u,b,z}
        assert den.free_symbols<={L,G,e}
        assert len(s.Poly(den,L,G,e).terms())==1
        p.append(f0)
    V={L:L*(2+2*z+L/2),u:b+(3*z+2-u)*u+L*z/2,b:6*z*(z-u)-b*(2*u-4-4*z-L/2),z:z*(4+3*z+L/2-u)}
    dp=[s.expand(sum(s.diff(f,k)*a for k,a in V.items())) for f in p]
    q=s.Symbol('q')
    gb(p+dp+[z*q-1],[u,b,z,L,q],[s.Integer(1)])
    gb([h.subs(z,0) for h in p]+[L*q-1],[u,b,L,q],[2*u**2+u*L-2*b,4*u*b+b*L])
def soft(r,grp):
    # epsilon coefficients in the chart x large
    env=dict(m=4*z/(L*e),H=I*u,A=I*b*G,p0=1,t0=I,K=L*G,r=1/(L*G))
    out=[]
    for j in range(3):
        terms=[]
        for f in grp:
            d=max(f)
            w0=convert(r,f.get(d-j,r.zero),**env)
            if j==2:w0-=G*I*convert(r,r.diff(f[d],'t0'),**env)/2
            terms.append(s.expand(w0))
        out.append(s.Matrix(terms))
    J,E,E2=out
    intrinsic(J)
    for j,(u0,b0) in enumerate([(0,0),(-L/2,0),(-L/4,-L**2/16)]):
        at={u:u0,b:b0,z:0}
        T=J.jacobian([u,b,z]).subs(at)
        assert N(J.subs(at))==s.zeros(4,1)
        print('x chart base',u0,b0)
        if j==2:
            print('3-minor',s.factor(T[:3,:].det()))
            assert s.cancel(T[:3,:].det())!=0
            continue
        W=T[:,:2]
        print('2-minor',s.factor(W[:2,:].det()))
        inv=W[:2,:].inv()
        solve=lambda vec:N(-inv*vec[:2,:])
        proj=lambda vec:N(vec+W*solve(vec))
        V=solve(T[:,2])
        R=solve(E.subs(at))
        assert proj(T[:,2])==proj(E.subs(at))==s.zeros(4,1)
        co2=J.subs({u:u0+V[0]*z,b:b0+V[1]*z}).applyfunc(lambda p:s.expand(p).coeff(z,2))
        print('Z2',proj(co2))
        if j==1:
            assert proj(co2)[2]!=0
            continue
        assert proj(co2)==s.zeros(4,1)
        U=solve(co2)
        ep=s.Symbol('ep')
        vals={u:V[0]*z+U[0]*z*z+R[0]*ep,b:V[1]*z+U[1]*z*z+R[1]*ep,z:z}
        for c,d in [(3,0),(1,1),(0,2)]:
            ans=s.zeros(4,1)
            for ds,src in enumerate(out):
                if ds>d:continue
                for i,l0 in enumerate(src):
                    for (a0,a1,a2),coef in s.Poly(l0,u,b,z).terms():
                        if a0+a1+a2>c+d-ds:continue
                        term=vals[u]**a0*vals[b]**a1*z**a2
                        ans[i]+=coef*s.expand(term).coeff(ep,d-ds).coeff(z,c)
            P=proj(ans)
            print('Z^%d eps^%d'%(c,d),P)
            if c==3:assert P[2]!=0
            else:assert P==s.zeros(4,1)
def mass(r,grp):
    env=dict(m=4/(L*e),H=I*u,A=I*b*G,p0=X,t0=I*X,K=L*G,r=1/(L*G))
    J=[convert(r,f[max(f)],**env) for f in grp]
    E=[convert(r,f[max(f)-1],**env) for f in grp]
    assert all(h.subs(X,0)==0 for h in J[1:])
    for sgn in [1,-1]:
        p=s.expand(J[0].subs(u,t0+sgn))
        w0=-2*t0
        same(p.subs({X:0,b:w0}),0)
        piv=s.expand(p.diff(b).subs({b:w0,X:0}))
        assert piv!=0 and not piv.has(t0)
        print('m chart sign',sgn,'pivot',piv)
        for d in range(1,4):
            w0+=s.cancel(-s.expand(p.subs(b,w0)).coeff(X,d)/piv)*X**d
        W=s.Matrix([s.expand(s.expand(h.subs(u,t0+sgn)).subs(b,w0)) for h in J[1:]])
        # Specialization-safe gcd. Remove only powers of G,L,e and
        # numerical factors, then work over Q(L). L is transcendental
        # in both applications of this gcd.
        pair=[]
        for j0 in (0,2):
            h=s.Poly(W[j0].coeff(X,1),t0,domain='EX')
            for v0 in s.fraction(s.cancel(h.LC())):
                assert v0.free_symbols<={G,L,e} and len(s.Poly(v0,G,L,e).terms())==1
            h0=s.cancel(h.monic().as_expr())
            assert h0.free_symbols<={L,t0},h0
            hh=s.Poly(h0,t0,domain=s.QQ.frac_field(L))
            print('monic initial polynomial',s.factor(h0))
            pair.append(hh)
        common=s.gcd(*pair).monic().as_expr()
        print('initial C,b gcd',common)
        assert common==t0**(2 if sgn>0 else 1)
        C=N(s.Matrix([h.subs({u:sgn,b:0,X:0}) for h in E[1:]]))
        print('delta',C)
        assert C[0]==C[2]==0 and C[1]!=0
        def part(k):
            return N(W.applyfunc(lambda p:sum(p.coeff(X,d+1).coeff(t0,k-d)*X**d*t0**(k-d) for d in range(k+1))))
        assert part(0)==s.zeros(3,1)
        if sgn<0:
            first=part(1)
            det=s.factor(s.Matrix.hstack(first.diff(t0),first.diff(X),C).det())
            print('linear determinant',det)
            assert det!=0
        else:
            assert part(1)==s.zeros(3,1)
            q=part(2)
            print('quadratic',q)
            assert all(s.cancel(a/q[0]).free_symbols<={e,G,L} for a in q)
            sq=s.expand(q[0].subs(X,1))
            same(sq,-80*G*(5*t0-27)*(t0-4)/3)
            cub=part(3)
            aa=s.factor(cub[0]-s.cancel(q[0]/q[2])*cub[2])
            print('cubic combination',aa)
            same(aa,256*G*X*(t0**2+5*t0*X-27*X**2)/3)
def check():
    r=Reduced()
    T,A=s.symbols('H A')
    q=heads(r,[4]*4,H=1,A=2)
    same(convert(r,q[0]),8*A**2/(3*w**2*e*G))
    same(convert(r,q[1]).subs(A,0),4*x*G*T**4/3)
    mlarge(r)
    fs=polys(r)
    assert all(p.degrees()[r.idx['t0']]<=1 for p in fs)
    grp=[r.group(p,m=1,H=1,A=2,p0=1,t0=1) for p in fs]
    assert [max(f) for f in grp]==[4,5,5,5]
    soft(r,grp)
    mass(r,grp)
    print('L PROJECT CHECKS PASS')
if __name__=='__main__':check()
