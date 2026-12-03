"""Frenet jet rows as differential polynomials at a generic position prime."""
from pathlib import Path
import sys
from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X75"))
from alt1_faces import raw, PARAMS

MAXJET=10
NAMES=("t","x","s","y","b",*(f"s{j}" for j in range(1,MAXJET+1)),
       *(f"y{j}" for j in range(1,MAXJET+1)),*sorted(PARAMS))
R=fmpq_mpoly_ctx.get(NAMES)
G=dict(zip(NAMES,R.gens()))
t,x,s,y,b=(G[v] for v in NAMES[:5])

def deriv(f,field):
    return sum((f.derivative(NAMES.index(k))*z for k,z in field.items()),R.constant(0))

def env(field):
    E=dict(G)
    for pref,sign in (("Q",1),("Qb",-1)):
        z=(s+sign*y)*fmpq(1,2)
        for j in range(7):
            E[pref+str(j)]=z
            if j<6:
                z=deriv(z,field)+2*sign*(b*t-y)*z
    return E

def row(name,E):
    P=raw(name)
    deg=max(key[0] for key in P)
    z=R.constant(0)
    for (k,ex,be,mon),coeff in P.items():
        assert (deg-k)%2==0
        val=fmpq(coeff.numerator,coeff.denominator)*t**((deg-k)//2)*x**ex*b**be
        for var,e in mon:
            if var=="I":
                val*=(-1)**(e//2)
            else:
                val*=E[var]**e
        z+=val
    return z

def order0(f):
    return f%t

def exact_rows(names=("C3","L4_W11","W30","W31")):
    field={"t":2*t*(s-x),"x":G["hF"]-x**2+2*b*t*y-b*b*t*t}
    for key in ("s","y"):
        field[key]=G[key+"1"]
        for j in range(1,MAXJET):
            field[key+str(j)]=G[key+str(j+1)]
    E=env(field)
    return field,[row(name,E) for name in names]

