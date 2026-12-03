"""Velocity-principal rows and their restrictions to a=0 Xi conics."""
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[2]
RAW=json.loads((ROOT/"swarm/X73/brief/res_L45.json").read_text())
FLOW=json.loads((ROOT/"swarm/X64/lane/r4_exact.json").read_text())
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
    for branch in (0,1,2):
        env=dict(SECTION,g0=0,gb0=0)
        Y=u+v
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
        for name in ("L4_H03","L5_W12","L5_W21","L5_H04","L5_H22","L5_H40"):
            deg,out=top_raw(RAW[name],env)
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
        for name in ("L4_H03","L5_W12","L5_W21","L5_H04","L5_H22","L5_H40"):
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
            print(name,degree,s.factor(f0),s.factor(f1),flush=True)


if __name__=="__main__":
    import sys
    if "--double" in sys.argv:
        doubled()
    else:
        rows_on_conics()
