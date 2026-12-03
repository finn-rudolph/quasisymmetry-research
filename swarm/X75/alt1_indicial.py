"""Indicial rows on the finite-spin alternative-1 divisor, t=k^(-1/2)."""
import argparse
import sympy as s

from alt1_faces import PARAMS,raw


def variation(name, R, Zzero):
    P=raw(name)
    degree=max(k[0] for k in P)
    r,b,Z,U,V,A=s.symbols("r b Z U V A")
    if Zzero:
        Z=s.Integer(0)
    env={p:(s.Symbol(p),0) for p in PARAMS}
    env.update(hF=(s.Integer(1),0),I=(s.I,0))
    for base,sign in (("Q",1),("Qb",-1)):
        c=(2-R+sign*Z)/4
        h=(2*A-U+sign*V)/4
        for j in range(7):
            env[f"{base}{j}"]=(c,h)
            c,h=-sign*Z*c,(-R*r/2-sign*Z)*h-sign*V*c
    env["x"]=(s.Integer(1),A)
    by_var={}
    for (kp,xp,bp,mon),c in P.items():
        if kp!=degree:
            continue
        const=s.Rational(c)*b**bp
        factors=(("x",xp),)+mon
        for index,(variable,power) in enumerate(factors):
            if power==0 or not env[variable][1]:
                continue
            v=const*power
            for j,(var,e) in enumerate(factors):
                v*=env[var][0]**(e-int(j==index))
            by_var[variable]=by_var.get(variable,0)+v
    out=sum((s.factor(c)*env[k][1] for k,c in by_var.items()),s.Integer(0))
    return degree,s.factor(out/(s.I if name.startswith("W") or name=="L4_W11" else 1))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--R",type=int,choices=(1,2),default=1)
    a=p.parse_args()
    r,b,Z,U,V,A=s.symbols("r b Z U V A")
    for name in ("C3","L4_W11","W31","W30","H30"):
        deg,f=variation(name,s.Integer(a.R),a.R==2)
        # For 0<r<2 the kinematic row forces A=0 at both speeds.
        f=f.subs(A,0)
        print(name,deg,"U",s.factor(f.diff(U)),"V",s.factor(f.diff(V)),flush=True)
    print("EXIT 0")
