"""Velocity-principal rows and their restrictions to a=0 Xi conics."""
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[2]
RAW=json.loads((ROOT/"swarm/X73/brief/res_L45.json").read_text())
FLOW=json.loads((ROOT/"swarm/X64/lane/r4_exact.json").read_text())
LEVEL_FIVE=("L5_W12","L5_W21","L5_H04","L5_H13","L5_H22","L5_H31","L5_H40")
assert set(LEVEL_FIVE)=={name for name in RAW if name.startswith("L5_")}
t,c,d,a,u,v,j=s.symbols("t c d a u v j",nonzero=True)
SECTION=dict(K0=1,Kb0=1/t,g0=a,gb0=a/t,Q0=t*c,Qb0=d/t,Q1=t*c*u,Qb1=d*v/t,
             J=-s.I*c*d*j,I=s.I,u0=1,ub0=t,q0=1/(t*c),qb0=t/d)


def weight(var):
    if var in ("g0","gb0"):return 1
    if var=="J":return 2
    if var.startswith("Q"):return int(var.lstrip("Qb"))
    return 0


def top_raw(terms,env,cut=None):
    scores=[sum(weight(var)*e for var,e in mon) for n,d,mon in terms]
    degree=max(scores) if cut is None else cut
    answer=0
    for (n,div,mon),w in zip(terms,scores):
        if w==degree:
            answer+=s.Rational(n,div)*s.prod(env.get(var,s.Symbol(var))**exp for var,exp in mon)
    return degree,s.factor(answer)


def rows_on_conics():
    field,xi=full_field()
    Y=u+v
    assert s.expand(xi.subs(a,0)-16*c*d*t**2*(u*Y-j)*(j+v*Y))==0
    for w in (j-u*Y,j+v*Y):
        rhs=sum(w.diff(k)*f for k,f in field.items())
        assert s.expand(rhs.subs({a:0,j:j-w},simultaneous=True))==0
    for branch in (0,1,2):
        env=dict(SECTION,g0=0,gb0=0)
        for n in range(7):
            if branch==0:
                q=u**n;b=(-u)**n+n*(-u)**(n-1)*Y if n else 1
            elif branch==1:
                b=v**n;q=(-v)**n+n*(-v)**(n-1)*Y if n else 1
            else:
                # D(u+v)=-(u+v)^2, so on v=-u we have Du=j,Dj=0.
                if n==0:
                    q=b=s.S.One
                else:
                    q=s.expand(j*q.diff(u)+u*q)
                    b=s.expand(j*b.diff(u)-u*b)
            env[f"Q{n}"]=t*c*q;env[f"Qb{n}"]=d*b/t
        print("component",branch,flush=True)
        for name in ("L4_H03",)+LEVEL_FIVE:
            deg,out=top_raw(RAW[name],env)
            assert branch==2 or out==0
            print(name,deg,out,flush=True)


def doubled():
    """Restrict to the three doubled velocity curves, with a^2=0, h=0."""
    for branch in (0,1,2):
        Y=u+v
        if branch==0:
            D0=lambda p: -Y**2*p.diff(v)
            D1=lambda p: 3*u*p.diff(u)/2-(2*u+v/2)*p.diff(v)
            pvel,bvel=(u,0),(v,0)
        elif branch==1:
            D0=lambda p: -Y**2*p.diff(u)
            D1=lambda p: 3*v*p.diff(v)/2-(2*v+u/2)*p.diff(u)
            pvel,bvel=(u,0),(v,0)
        else:
            D0=lambda p: j*p.diff(u)
            D1=lambda p: -2*u*p.diff(u)/3+11*j*p.diff(j)/6
            pvel,bvel=(u,0),(-u,s.Rational(2,3))
        env={key:(val,0) for key,val in SECTION.items()}
        env["g0"]=(0,1);env["gb0"]=(0,1/t)
        for base,(x0,x1),fac in (("Q",pvel,t*c),("Qb",bvel,d/t)):
            z0,z1=s.S.One,s.S.Zero
            for n in range(7):
                env[f"{base}{n}"]=(fac*z0,fac*z1)
                z0,z1=s.expand(D0(z0)+x0*z0),s.expand(D0(z1)+D1(z0)+x0*z1+x1*z0)
        print("double",branch,flush=True)
        for name in ("L4_H03",)+LEVEL_FIVE:
            terms=RAW[name]
            scores=[sum(weight(k)*e for k,e in mon) for n,div,mon in terms]
            degree=max(scores)
            f0=f1=0
            for (num,div,mon),w in zip(terms,scores):
                if w!=degree:
                    continue
                p0,p1=s.Rational(num,div),0
                for k,e in mon:
                    x0,x1=env.get(k,(s.Symbol(k),0))
                    p0,p1=p0*x0**e,p1*x0**e+p0*e*x0**(e-1)*x1
                f0+=p0;f1+=p1
            f0,f1=s.factor(f0),s.factor(f1)
            assert branch==2 or f0==0
            if name=="L4_H03" and branch!=2:
                assert s.expand(f1+16*c*d*t**2*(u if branch==0 else v)**2*Y/3)==0
            print(name,degree,f0,f1,flush=True)


def full_field():
    allrows={name:top_raw(FLOW[name],SECTION)[1] for name in ("Q2","Qb2","Xi","ImQQ3")}
    q2=s.factor(allrows["Q2"]/(t*c)); b2=s.factor(allrows["Qb2"]*t/d)
    du=s.factor(q2-u**2);dv=s.factor(b2-v**2)
    dj=s.factor((v*q2-u*b2)/2+s.I*allrows["ImQQ3"]/(c*d)-j*(u+v))
    return {t:-2*a*t,c:c*u,d:d*v,a:-a*a,u:du,v:dv,j:dj},allrows["Xi"]


def axial():
    fld,xi=full_field()
    for var,f in fld.items():
        print(var,s.collect(s.expand(f),a),flush=True)
    print("Xi field parameters",sorted(str(q) for q in xi.free_symbols-{t,c,d,a,u,v,j}),flush=True)
    print("Xi at axial point",s.factor(xi.subs({a:1,u:0,v:0,j:0})),flush=True)


def integrate():
    field,xi=full_field()
    y,z,b,g=s.symbols("y z b g")
    om=s.Symbol("omF")
    sub={a:1,u:(y+z)/2,v:(y-z)/2,j:b,om:4+16*c*d*t*g}
    def E(f):
        return s.factor(sum(f.diff(var)*df for var,df in field.items()).subs(sub,simultaneous=True))
    assert s.expand(E((u+v)/a)-(y/2-y*y+2*g))==0
    assert s.expand(E((u-v)/a)-((1-y)*z+2*b))==0
    assert s.expand(E(j/a**2)-((s.Rational(9,2)-y)*b-s.Rational(5,4)*z))==0
    assert s.expand(E((om-4)/(16*c*d*t))-(2-y)*g)==0
    normalized=s.factor(xi.subs(sub,simultaneous=True)/(c*d*t**2))
    assert not (normalized.free_symbols-{y,z,b,g})
    print("Xi/(cdt²a⁴)",normalized,flush=True)
    A,B,C,P,Q,x=s.symbols("A B C P Q x")
    S=A+B*x+C*x**4
    orbit={y:(B*x/2+2*C*x**4)/S,z:(P*x**4+Q*x**7)/S,
           b:(P*x**4/2+5*Q*x**7/4)/S,g:(3*C*x**4/2)/S}
    # Denominator clears before collecting big expanded polynomials.
    ring=s.Poly(normalized,y,z,b,g)
    numer=[s.cancel(S*orbit[k]) for k in (y,z,b,g)]
    p=0
    for ex,coeff in ring.terms():
        p+=coeff*S**(4-sum(ex))*s.prod(n**e for n,e in zip(numer,ex))
    co=s.Poly(p,x)
    cc={ex[0]:s.factor(val) for ex,val in co.terms()}
    print(list(cc.items()),flush=True)
    assert len(cc)==19
    assert cc[4]==105*B**4/4 and cc[22]==-6*C**2*Q**2 and cc[14]==-28*A**2*Q**2
    assert s.expand(cc[16].subs({B:0,Q:0})-3*C**2*(4*C**2-P**2))==0
    assert s.expand(cc[8]-A**2*(4*C**2-P**2))==0
    assert all(s.expand(val.subs({B:0,Q:0,P:2*C}))==0 for val in cc.values())
    assert all(s.expand(val.subs({B:0,Q:0,P:-2*C}))==0 for val in cc.values())
    for active in ("Q","Qb"):
        env=dict(SECTION,g0=1,gb0=1/t)
        x0=(om-4)/(12*c*d*t)
        for base,coef in (("Q",t*c),("Qb",d/t)):
            for n in range(7):
                env[base+str(n)]=coef*(1 if n==0 else (x0 if base==active and n<=2 else 0))
        print("isolated branch",active,flush=True)
        for name in ("L4_H03",)+LEVEL_FIVE:
            deg,out=top_raw(RAW[name],env)
            assert out==0
            print(name,deg,out,flush=True)


if __name__=="__main__":
    import sys
    if "--integrate" in sys.argv:
        integrate()
    elif "--axial" in sys.argv:
        axial()
    elif "--double" in sys.argv:
        doubled()
    else:
        rows_on_conics()
