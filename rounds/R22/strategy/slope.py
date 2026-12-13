"""S6 check of constant complex slope using X87. From repository root
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run S6 rounds/R22/strategy/slope.py
"""
from swarm.X87.boozer import AxisRing, Geometry, Sources
def setup(sign):
    jets=[f"v{j}" for j in range(8)]
    r = AxisRing(["k","L","n","H","J","c","R"]+jets)
    k,L,n,H,J,c,v = (r.g[s] for s in ("k","L","n","H","J","c","v0"))
    if sign:
        c=sign*J
    r.rules=[J**2+1,k*L-1,n*H-1]
    r.nu,r.ni,r.k,r.ki,r.sigma=n,H,k,L,J*L**2-c
    r.tau=r.red(r.g["I2"] + n*(J*(v+c)-(1+c*c)*k*k/2))
    r.derivatives.update(k=n*k*v,L=-n*L*v)
    r.derivatives.update({s:n*r.g[t] for s,t in zip(jets,jets[1:])})
    r.last_jets.append("v7")
    obj=Geometry(r,Sources(r))
    obj.first()
    q=obj.level(2)["Q2"]
    rows=obj.level(3)
    h=r.red(rows["C32"]-k*k*H*r.D(r.D(q))/8)
    return r,k,L,n,H,J,c,v,q,h,rows["Q3"]
import sympy as sy

for sign in [1,-1,0]:
    r,k,L,n,H,J,c,v,q,h,w=setup(sign)
    u = r.g["v1"]
    pos=r.idx["v1" if sign else "v2"]
    assert q.degrees()[pos]==1 and all(d<=0 for d in q.degrees()[pos+1:r.idx["v7"]+1])
    a=q.derivative(pos)
    print("case",sign,"highest coefficient",a)
    if sign:
        assert a==2*k**2*n**2/3
        v1=r.red(u-q*(3*L**2*H**2/2))
        sub=[v1 if nm=="v1" else r.g[nm] for nm in r.names]
        def im(f): return r.red(f.compose(*sub))
        assert not im(q)
        sub[r.idx["v2"]]=im(r.D(v1)*H)
        h0=im(h)
        assert h0.degrees()[r.idx["v0"]]==3 and v1.degrees()[r.idx["v0"]]==1
        assert all(d<=0 for d in h0.degrees()[r.idx["v1"]:r.idx["v7"]+1])
        assert h0.derivative(r.idx["v0"]).derivative(r.idx["v0"]).derivative(r.idx["v0"])==12*k**2*n**3*J
        assert h0.degrees()[0]<=2 and v1.degrees()[0]<=0
        print("C32 is cubic in v with top 2 J k^2 n^3. All coefficients O(k^2). PASS")
        continue
    R=r.g["R"]
    b=1+c*c
    r.rules.append(b*R-1)
    assert a==-b*4*k**2*n**4*J/3
    v2=r.red(r.g["v2"]-q*3*J*L**2*H**4*R/4)
    sub=[v2 if nm=="v2" else r.g[nm] for nm in r.names]
    def im(f): return r.red(f.compose(*sub))
    assert not im(q)
    for j in range(3,6):
        sub[r.idx["v"+str(j)]]=im(r.D(sub[r.idx["v"+str(j-1)]])*H)
    h0=im(h)
    w0=im(w)
    for f in v2,h0,w0:
        assert all(d<=0 for d in f.degrees()[r.idx["v2"]:r.idx["v7"]+1])
    def bound(f,d,func):
        for m in r.red(f).to_dict():
            assert func(m)<=d,(m,d)
    iv,iu=r.idx["v0"],r.idx["v1"]
    K=lambda m: m[0]-m[1]
    deg=lambda m: m[iv]+2*m[iu]
    def face(f,func,d):
        bound(f,d,func)
        return r.ctx.from_dict({m:y for m,y in f.to_dict().items() if func(m)==d})
    def ss(f,v1,v2):
        z=[r.g[nm] for nm in r.names]
        z[iv],z[iu]=v1,v2
        return r.red(f.compose(*z))
    # Nonzero c. Two possible balances in u at k infinity, v independent.
    B1=v**2+c*v/4+c*c/16+u/2
    B2=2*v**2-11*c*v/4+c*c/8+r.one/2+u
    for f,base,d,expr,top in [(h0,n**5*b,6,b**2*B1,2*u**2),(w0,n**6*J*c*b**2,8,b**2*B2,8*u**2)]:
        assert f.degrees()[iu]==2
        assert not r.red(face(f,K,d)-base*k**d*expr)
        if f==h0:
            assert not r.red(f.derivative(iu).derivative(iu)*u**2/2-base*k**(d-4)*top)
        assert not r.red(face(f,lambda m:K(m)+4*m[iu],d+4)-base*(k**d*u*(r.one/2 if f==h0 else 1)*b**2+k**(d-4)*top))
    print("nonzero c. Two k-faces of C32, Q3, v independent. PASS")
    # c=0, v infinity after translating u by -2v^2.
    hZ,wZ=[ss(f,v,u-2*v*v).subs({"c":0,"R":1}) for f in (h0,w0)]
    assert not r.red(face(hZ,lambda m:m[iv]+m[iu],2)-
         (-k**4*n**3*v**2+2*k**2*n**5*u**2+k**2*n**3*J*v*u-8*n**5*J*v*u+4*n**3*v**2))
    assert not r.red(face(wZ,lambda m:m[iv]+m[iu],4)-(96*n**6*J*v**3*u-48*n**4*v**4))
    z0=-J*H**2/2
    assert ss(face(hZ,lambda m:m[iv]+m[iu],2),v,z0*v)==-k**4*n**3*v**2
    print("c=0. Two v-faces after translating u. PASS")
    # Algebraic v over k. Upper hull for C32 and first equation.
    assert not r.red(face(v2,K,2)+k**2*J*b*B2)
    assert not r.red(face(h0,lambda m:K(m)+2*deg(m),10)-n**5*b*(k**6*b**2*(v**2+u/2)+2*k**2*(u+2*v**2)**2))
    assert not r.red(face(v2,lambda m:K(m)+2*deg(m),6)+k**2*J*b*(2*v**2+u)+4*v*u)
    assert not r.red(face(h0,deg,4)-2*k**2*n**5*b*(u+2*v**2)**2)
    print("unbounded v. Weight faces PASS")
    # Bounded v. Direct uneliminated Q3, evaluate on the only possible cv.
    high=face(w,K,6)
    regular=high.subs({f"v{j}":0 for j in range(1,8)}).subs({"k":1,"n":1})
    assert high.subs({f"v{j}":0 for j in range(1,8)})==k**6*n**6*regular
    C,V=sy.symbols("c v0")
    p=sy.sympify(str(regular).replace("^","**"))
    assert p.free_symbols<={C,V}
    def numerator(f):
        return sy.cancel(f.subs({V:2/(13*C)})).as_numer_denom()[0]
    rows=[numerator(V**2+C*V/4+C**2/16),numerator(p)]
    assert sy.gcd(*rows)==1
    print("bounded v. Coprime after cv=2/13:",*(sy.factor(f) for f in rows))
    # v ~ a k^2. First non-leading exponent e, and then the constant correction.
    a=-J*b/4
    t=r.g["v7"]
    e=r.g["v6"]
    lead=face(h0,lambda m:K(m)+2*deg(m),10)
    perturb=ss(lead,v*0+a*k**2+t,2*a*a*k**4+(2+e)*a*k**2*t)
    assert not r.red(perturb.derivative(r.idx["v7"]).subs({"v7":0})+k**8*n**5*b**3*(6+e)*a/2)
    g=a*k**2+t
    rhs=ss(v2,g,2*a*k*k*g)
    e1=r.red(rhs-4*a*k*k*g*(2*a*k*k+t))
    e2=ss(h0,g,2*a*k*k*g)
    assert not r.red(face(e1,K,4)-k**4*(J*b*H**2/16+b*b*(c+t)/4))
    assert not r.red(face(e2,K,8)-k**8*n**5*3*J*b**4*(t+c)/4)
    print("v = a k^2 + ... . First two corrections PASS")
