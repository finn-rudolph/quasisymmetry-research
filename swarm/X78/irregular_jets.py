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

def main():
    field,rows=exact_rows()
    for k,f in zip(("C3","L4_W11","W30","W31"),rows):
        print(k,"terms",len(f),"L0",order0(f),flush=True)
    c,w,sm,di=rows
    # The two exact row combinations have algebraic t^0 parts in x,s,y.
    pol=di-deriv(c,field)+(2*s+2*x)*c
    mix=sm-fmpq(35,4)*w
    print("P:",order0(pol),"mix/Y",order0(mix).derivative(NAMES.index("y")))
    assert set(v for v in NAMES if order0(pol).derivative(NAMES.index(v)))<=set(PARAMS)|{"s","x","b"}
    from fractions import Fraction
    base=[c,w]
    solve=[]
    for key,i0,gen in [("s",1,c),("y",2,w/2)]:
        f=gen
        for j in range(i0,MAXJET-1):
            rem=f+G[key+str(j)]
            solve.append((key+str(j),dict(rem.terms())))
            f=deriv(f,field)
    e0={key:f-order0(f) for key,f in (("P",pol),("M",mix),("DPremainder",deriv(pol-order0(pol),field)))}
    for p in (Fraction(1,2),Fraction(2,3),Fraction(1,1)):
        wt=dict.fromkeys(NAMES,0);wt["t"]=-1
        for key in ("s","y"):
            for j in range(1,MAXJET+1):wt[key+str(j)]=p*j
        def degree(terms):
            wvec=[wt[z] for z in NAMES]
            return max(sum(w*int(v) for w,v in zip(wvec,e) if v) for e in terms)
        for n in range(1,16):
            prev=wt.copy()
            for key,f in solve:wt[key]=min(wt[key],degree(f))
            if wt==prev:break
        print("p",p,"state rates",[[str(wt[key+str(j)]) for j in range(1,8)] for key in ("s","y")])
        for tag,f in e0.items():
            ts=dict(f.terms())
            d=degree(ts)
            ts=[e for e in ts if degree([e])==d]
            print(tag,d,[(prodstr(e),len(ts)) for e in ts[:5]],flush=True)

def prodstr(e):
    return " ".join(f"{v}^{w}" for v,w in zip(NAMES,e) if w)


if __name__=="__main__":main()
