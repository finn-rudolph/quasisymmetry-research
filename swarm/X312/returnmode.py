"""One frequency on a closed definite circular axis with a rational plateau."""
from flint import fmpq as Q
import traceback
import sys
import sympy as sp

from swarm.X152.meridian import Meridian


def setup(k0=1,n0=2,top=4,mode=1,even=True,secondary=False):
    r=Meridian("eps ii A R C D U S E")
    t,i,A,R,C,D=r.get("eps ii A R C D")
    u,s,e=r.get("U S E")
    r.rules=[t**(3 if secondary else 2),i*i+1]
    k,n=Q(k0),Q(n0)
    K=k**2
    r.k=r.red(k*(1+t*A/2+t**2*(u/2-A**2/8)))
    r.L=r.red((1-t*A/2+t**2*(3*A**2/8-u/2))/k)
    assert r.red(r.L*r.k-1)==0
    r.n,r.h=r.R.constant(n),r.R.constant(1/n)
    r.sigma=r.red(-i*t*(R+s*t))
    r.tau=r.z
    r.p["I2"]=n*(K+1/K)/2
    r.p["c03"]=0
    if even:
        for j in ('b11','c21','e31','e13','g41','g23','g05'):
            r.p[j]=0
    r.d["eps"]=mode*n*i*t
    r.tau=r.red(r.p['I2']-r.k**2*(r.D(r.sigma)+n*(1+r.sigma**2+r.L**4))/2)
    U,V=r.one,r.z
    for _ in range(mode):
        U,V=U-r.y*V,r.y*U+V
    r.osc[mode]=t*C*(i*U+V)
    r.osc[mode+2]=t*D*r.q*(i*U+V)
    if secondary:
        assert mode==1
        r.osc[2]=t*t*e*(i*(1-r.y**2)+2*r.y)
    pol=r.compute(top)
    return r,pol


def decode(r,pol,power=1):
    names=sp.symbols(' '.join(r.names))
    def sym(p):
        return sum((sp.Rational(str(c))*sp.prod(n**j for n,j in zip(names,m) if j)
                    for m,c in p.to_dict().items()),sp.S.Zero)
    base,first={},{}
    for k,f in pol.items():
        b=r.coeff(f,eps=0)
        z=r.coeff(f,eps=power)
        assert not b.degrees()[r.idx["ii"]]>0
        if b:
            base[k]=sp.factor(sym(b))
        if z:
            for j in (0,1):
                v=r.coeff(z,ii=j)
                if v: first[k+"ri"[j]]=sp.factor(sym(v))
    return base,first


def metric_setup(top,secondary=False):
    """Same test in the flat-metric recursion, including all sources."""
    from swarm.X87.boozer import AxisRing,Sources,series
    from swarm.X312.metricd import Definite,View

    r=AxisRing("eps ii C D U S E".split())
    t,i,C,D,U,S,E=(r.g[k] for k in ("eps","ii","C","D","U","S","E"))
    r.rules=[t**(3 if secondary else 2),i*i+1]
    r.derivatives={"eps":2*i*t}
    r.nu,r.ni=r.one*2,r.one/2
    r.k=r.red(1+t/2+t**2*(U/2-r.one/8))
    r.ki=r.red(1-t/2+t**2*(3*r.one/8-U/2))
    r.sigma=r.red(-i*t*t*S)
    r.tau=r.red(2-r.k**2*(r.D(r.sigma)+2*(1+r.sigma**2+r.ki**4))/2)
    src=Sources(r,dict.fromkeys(['j2','j4','b11','c21','c03','e31','e13','g41','g23','g05'],0)
                |{'I2':2})
    for j,f in [(1,t*C*(i*r.u+r.v)),(3,t*D*r.q*(i*r.u+r.v)),
                (2,t*t*E*(i*(r.u**2-r.v**2)+2*r.u*r.v))]:
        assert r.red(r.D(f)+r.nu*r.angle(f))==0
        src.beta[j]+=r.red(f)
    src.betaS={j:series(r,src.S,src.beta,j) for j in range(5)}
    # The basis-change composition uses the generator list in its original order.
    X=-2*r.sigma
    class LocalView(View):
        def __init__(self,r,source):
            self.parent,self.source=r,source
            self.x,self.z,self.K,self.r,self.b=r.u,r.v,r.k**2,r.ki**2,r.nu
            self.ib,self.X,self.half=r.ni,X,Q(1,2)
            self.g=dict(r.g,p0=r.red(r.ki*r.D(r.k)+X),I2=r.one*2)
    m=Definite(LocalView(r,src),top-1)
    m.run()
    out={}
    for j in range(2,top+1):
        out.update(m.fixed(j))
    # Decode using the same scalar coefficient extraction as for Meridian.
    r.coeff=lambda p,**kw:Meridian.coeff(r,p,**kw)
    r.R=r.ctx
    return r,out


def run(metric=False):
    make=metric_setup if metric else setup
    print("Flat metric" if metric else "Meridian")
    base,first=decode(*make(top=5))
    _,quad=decode(*make(top=4,secondary=True),power=2)
    print("Computed P6 linearized and P5 second harmonic.")
    C,D,A,R,pp,pp2,b20,b02,c12,c30,I4,e04,e22,e40=sp.symbols(
        'C D A R pp pp2 b20 b02 c12 c30 I4 e04 e22 e40')
    sol={} if metric else {A:1,R:0}
    lower={k:v for k,v in {**base,**first}.items() if "5" not in k}
    def add(update):
        sol.update(update)
        for k in sol:
            sol[k]=sp.factor(sp.sympify(sol[k]).xreplace(update))
    for k,v in [('Q2',b02),('Q3',I4),('C32',c12),('Q2r',b20),('Q3r',c30),('C32r',pp)]:
        f=sp.factor(lower[k].xreplace(sol))
        print(k,"pivot",v,sp.factor(f.diff(v)))
        a=f.diff(v)
        assert f.diff(v,2)==0 and a!=0
        if v==pp:
            assert sp.factor(a+(2*C+255)/48)==0
            assert f.subs(C,-sp.Rational(255,2)).is_zero is False
            print("  exceptional residual",f.subs(C,-sp.Rational(255,2)))
        else:
            assert a.is_Rational
        add({v:sp.factor(-f.subs(v,0)/f.diff(v))})
    end=[lower[k].xreplace(sol) for k in ["Q4","C42","Q4r","C42r","C43i"]]
    unknowns=[D,pp2,e04,e22,e40]
    mat,rhs=sp.linear_eq_to_matrix(end,*unknowns)
    print("End matrix det",mat.det())
    assert mat.det().is_Rational and mat.det()!=0
    add(dict(zip(unknowns,map(sp.factor,mat.inv()*rhs))))
    for k,v in lower.items():
        assert sp.cancel(v.xreplace(sol))==0,k
    print("P5 solution family. P =",sol[pp])
    print("At C=1")
    for k,v in sol.items():
        print("  ",k,sp.sympify(v).subs(C,1))
    print("P6 residuals")
    upper=[z for k,z in {**base,**first}.items() if '5' in k]
    w=sp.symbols('g50 g32 g14 I6 pp4')
    M,vec=sp.linear_eq_to_matrix([z.xreplace(sol) for z in upper],*w)
    print(M)
    print("pivots",M.rref()[1])
    assert M.shape==(7,5) and M.rref()[1]==(0,1,2,3) and not M.free_symbols
    def num(x):
        return sp.Poly(sp.cancel(x).as_numer_denom()[0],C,domain=sp.QQ)
    def report(fs):
        common=None
        for f in fs:
            pol=num(f)
            print("  degree",pol.degree(),"at 1",sp.factor(f.subs(C,1)))
            common=pol if common is None else common.gcd(pol)
        print("gcd",sp.factor(common.as_expr()))
        return common
    checks=[q.dot(vec) for q in M.T.nullspace()]
    assert report(checks).degree()==0
    print("Second harmonic residuals")
    M,u=sp.linear_eq_to_matrix([sp.cancel(v.xreplace(sol)) for v in quad.values()],
                              *sp.symbols("U S E"))
    print("Second harmonic equation order",list(quad))
    W=M.row_join(u)
    assert W.shape==(6,4)
    for entry in list(W)+list(vec)+list(sol.values()):
        d=sp.cancel(entry).as_numer_denom()[1]
        assert not sp.cancel(d/(2*C+255)**sp.degree(d,C)).free_symbols
    checks=[W.extract([0,1,2,j],range(4)).det(method="domain-ge") for j in range(3,6)]
    assert report(checks).degree()==0
    print("END.")


if __name__=="__main__":
    try:
        run()
        run(True)
    except Exception:
        traceback.print_exc()
        print("FAIL. Return mode calculation unfinished.")
        sys.exit(3)
