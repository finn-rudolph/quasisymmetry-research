"""Check X162's direct two-variable comparison from the X160 referee's
complex Fourier disk and Poisson bracket equations. No X162 or X161 imports.
Only the published differential combinations use X151 data.
"""
from functools import lru_cache
from pathlib import Path
import re
import traceback
from flint import fmpq as Q, fmpq_mpoly, fmpq_mpoly_ctx
from swarm.X160.review.disk import Disk


def consequences(r):
    src = r.build()
    # Define the consequences using only four longitudinal equations.
    table = dict(Q=src["Q2"], C=src["C32"], M=src["Q3"], N=src["C43"])
    path = Path("swarm/X151")
    alias = dict(x="X", ki="L", nu="n", ni="h")
    def multiplier(a):
        text = re.sub(r"\b(x|ki|nu|ni)\b", lambda m:alias[m[0]], a)
        return fmpq_mpoly(text, r.ring)
    @lru_cache(None)
    def derivative(name, d):
        return r.D(derivative(name, d-1)) if d else table[name]
    for row, initial, i, expr in re.findall(r"^([CM])([QC])([012]) (.+)$",
                                     (path/"row_lifts.txt").read_text(), re.M):
        # C on the RHS of the M lift is the original C32.
        f = src["Q2" if initial=="Q" else "C32"]
        for _ in range(int(i)):
            f = r.D(f)
        table[row] = r.clean(table[row] + multiplier(expr)*f)
    for line in (path/"drop43.txt").read_text().splitlines():
        key, _, expr = line.partition(" ")
        if key == "jet":
            order, _, expr = expr.partition(" ")
            name, d = "Q", int(order)
        elif re.fullmatch("[QCM]1*",key):
            name, d = key[0], len(key)-1
        else:
            continue
        table["N"] = r.clean(table["N"] - multiplier(expr)*derivative(name,d))
    print("Q C M N terms", [len(p) for p in table.values()])
    return table


def test(r, rows, g):
    # H=tZ. Use polynomials modulo t^3. D/(jn) acts directly on
    # t,Z and V(z), where W is the independent logarithmic Z derivative.
    profiles = "n h I2 I4 pp2 b20 c12 e40 e31 e22 e13 e04".split()
    extra = "t Z j T V W x2 u2 t2 A O B F d0".split()
    ring = fmpq_mpoly_ctx.get(extra+profiles)
    v = dict(zip(extra+profiles,ring.gens()))
    t,Z,j,T,V,W,x2,u2,t2,A,O,B,F,d = (v[s] for s in extra)
    n,h = v['n'], v['h']
    zero, one = ring.constant(0),ring.constant(1)
    def reduce(p):
        return p % (t**3) % (j*j+1) % (T*T-g) % (n*h-1)
    def sub(p, **replace):
        return reduce(p.compose(*(replace.get(s,a) for s,a in v.items())))
    def coeff(f,s,m):
        for i in range(m):
            f = f.derivative(s)/(i+1)
        return f.subs({s:0})
    X = 1+2*t*Z*h*T+t*t*x2
    U = t*V+t*t*u2
    spin = T+t*T*V+t*t*t2
    def diff(p):
        # The second-order slots are arbitrary series in Z, but hit by
        # the variable Euler coefficient only in order >=3.
        for slot in ("x2","t2","u2","W"):
            assert not (p.derivative(slot) % (t*t))
        return reduce(t*p.derivative('t')+(X-U-1)*(Z*p.derivative('Z')+W*p.derivative("V")))
    assert not reduce(diff(X)-X*X+1-(t*Z)**4+2*t*Z*h*spin)
    E = -Q(1,2)-3*g
    C = (58*g*g+8*g+1)/6
    values = {s:v[s] for s in profiles}
    values.update(b02=v['b20']+E,b11=zero,c21=zero,c30=v['c12']+C,
                  pp=2-2*v['b20']+2*E-d, X=j*n*X,
                  a=j*n*(A+O*t*t),b=-n*(A-O*t*t),
                  c=j*n*n*B,d=-n*n*B,c3=j*n**3*F,d3=-n**3*F)
    # Values above represent t^m times each harmonic, and below
    # H times each jet of Y. Generate with the differential operator.
    p, y = j*n*U, spin
    for i in range(6):
        values["P"+str(i)], values["T"+str(i)] = p,y
        p = reduce(j*n*diff(p))
        y = reduce(j*n*(diff(y)-(X-U)*y))
    weights=dict(k=1,L=-1,**{"T"+str(i):1 for i in range(6)})
    harmonics=dict(a=1,b=1,c=2,d=2,a3=1,b3=1,c3=3,d3=3)
    @lru_cache(None)
    def product(factors):
        if not factors:
            return one
        a,i=factors[-1]
        return reduce(product(factors[:-1])*values[a]**i)
    eq={}
    for key,loss in dict(Q=2,C=3,M=2,N=4).items():
        total=zero
        for mon,c in rows[key].to_dict().items():
            powers={a:i for a,i in zip(r.names,mon) if i}
            zpow=loss-sum(weights.get(a,0)*i for a,i in powers.items())
            tpow=zpow-sum(harmonics.get(a,0)*i for a,i in powers.items())
            assert zpow>=tpow>=0
            if tpow<=2:
                tail=tuple((a,i) for a,i in powers.items() if a not in ('k','L'))
                total+=c*Z**zpow*t**tpow*product(tail)
        eq[key]=reduce(total*(-j*h)**(2+(key=="N")))
        assert not coeff(eq[key],"t",0)
    linear=coeff(eq["Q"],"t",1)
    sol=Z*h*T*(d+Q(21,4))+Z**2*A/4 if g>0 else 2*Z*h*T*(9-d)-Z**2*A/2
    assert not sub(linear,V=sol)
    pivot=linear.derivative("V")
    assert pivot.is_constant() and pivot
    env=dict(V=sol,W=Z*sol.derivative('Z'))
    c1=sub(coeff(eq["C"],"t",1),**env)
    print("g",g,"Q1 pivot",pivot,"V",sol,"C1",c1)
    if g>0:
        assert c1==-B*Z**3/2-Z*h/8
        return
    assert c1==-B*Z**3/2+Z*h*(3*d/4-Q(13,2))
    def specialize(a):
        return sub(sub(a,**env),d0=one*26/3,B=zero)
    m1=specialize(coeff(eq["M"],"t",1))
    pressure=sub(specialize(values['pp']),b20=-one/6)
    print("M1",m1,"required pp",pressure)
    assert m1==Z*T*h*(3+18*v["b20"]) and pressure==-Q(4,3)
    test=eq["N"]+(127*eq["Q"]-56*T*eq["C"]+2*eq["M"])/15
    a2=coeff(test,"t",2)
    before=sub(a2,**env).derivative("x2")
    assert before==-d*d/15+62*d/45-Q(104,15)
    out=specialize(a2)
    # Check full cancellation *before* Z coefficient extraction.
    assert all(not out.derivative(s) for s in "V W x2 u2 t2 O".split())
    print("x2 multiplier before fixing d0",before)
    print("full coefficient of t^2 with b20 and F free",out)
    assert coeff(out,"Z",4)==31*A*A/30
    print("[t^2 Z^4]",coeff(out,"Z",4))


if __name__=="__main__":
    try:
        r=Disk()
        rows=consequences(r)
        for g in [Q(1,2),Q(-1)]:
            test(r, rows, g)
        print("PASS")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
