"""X162. Final obstruction in the original double series in Z and t.

No chosen characteristic. Diff = t d/dt + (X-U-1) Z d/dZ. Work at
integer orders 0, 1 and 2, justified by the semigroup in projection.md.
A,B,F are independent of Z. V and the second-order coefficients are
arbitrary series in Z until forced. Keep the derivative Z dV/dZ.
"""
import traceback
from flint import fmpq as Q
from cartesian import raw, reduced
from series import Ring


def check(tab, g):
    r = Ring("J T Z X2 V dV U2 T2 A O B F W d0")
    j,T,Z,x2,V,dv,u2,v2,A,O,B,F,W,d = r.get("J T Z X2 V dV U2 T2 A O B F W d0")
    n,h = r.n,r.h
    r.rules[:0] = [j*j+1, T*T-g]
    E,C = -Q(1,2)-3*g,(58*g*g+8*g+1)/6
    fixed = dict(b11=r.z,c21=r.z,b02=r.g["b20"]+E,c30=r.g["c12"]+C,
                 pp=2+2*E-2*r.g["b20"]-d,I2=W*h)
    weights = {f"{a}{i}":int(a=="T") for a in "PT" for i in range(10)}
    weights.update(x=0,a=1,b=1,c=2,d=2,a3=1,b3=1,c3=3,d3=3)
    blocks = {}
    for name,power in dict(Q=2,C=3,M=2,N=4).items():
        parts = r.scaled(tab[name],power,weights,2,fixed,Q(1))
        # A block of loss i carries H^i=Z^i t^i. The normalized variables
        # supplied below include their own H^weight, even for oscillators.
        blocks[name] = [(i,w,r.trim(a*Z**i)) for i,w,a in parts]
        assert not any("a3" in w or "b3" in w for i,w,a in parts)

    def euler(f):
        assert not any(f.derivative(k) for k in ("dV","X2","U2","T2"))
        return r.trim(Z*f.derivative("Z")+dv*f.derivative("V"))

    # Riccati at orders one and two. The new term Z*T1 has pivot Z,
    # a nonzero divisor. Test directly that T1=T*V solves it.
    x1 = 2*Z*T*h
    rate = [r.z,x1-V,x2-u2]
    assert not r.trim(x1-2*x1+2*Z*T*h)
    assert not r.trim(2*x2+rate[1]*euler(x1)-2*x2-x1*x1+2*Z*T*V*h)

    def deriv(f,loss):
        # H^loss * Diff( H^(-loss) * f )
        a,b,c = f
        return [r.trim(-loss*a),
                r.trim((1-loss)*b+rate[1]*(euler(a)-loss*a)),
                r.trim((2-loss)*c+rate[1]*(euler(b)-loss*b)+rate[2]*(euler(a)-loss*a))]

    def put(name,coeff,fac):
        jets[name]=[r.trim(fac*w) for w in coeff]

    jets={}
    put("x",[r.o,x1,x2],j*n)
    u,v=[r.z,V,u2],[T,T*V,v2]
    for i in range(10):
        put("P"+str(i),u,(j*n)**(i+1))
        put("T"+str(i),v,(j*n)**i)
        u,v=deriv(u,0),deriv(v,1)
    # H-scaled polarizations are exact Laurent polynomials in t.
    put("a",[A,r.z,O],j*n*Z)
    put("b",[A,r.z,-O],-n*Z)
    for m,amp,a,b in [(2,B,"c","d"),(3,F,"c3","d3")]:
        put(a,[amp,r.z,r.z],j*(n*Z)**m)
        put(b,[amp,r.z,r.z],-(n*Z)**m)
    row = []
    for i in range(3):
        row.append({a:r.trim(f*(-j*h)**(3 if a=="N" else 2))
                    for a,f in r.evaluate(blocks,jets,i).items()})
    assert not any(row[0].values())
    print("g",g)
    v1=r.solve(row[1]["Q"],"V")
    c1=r.sub(row[1]["C"],V=v1)
    assert not v1.derivative("dV")
    print("[t]U",v1,"[t]C",c1)
    if g>0:
        assert c1==-B*Z**3/2-Z*h/8
        return
    assert c1==-B*Z**3/2+(3*d/4-Q(13,2))*Z*h
    assert v1==2*Z*T*h*(9-d)-Z*Z*A/2
    # c1=0, so d=26/3 and B=0.
    sol=dict(V=v1,dV=euler(v1),B=r.z)
    # Optional pressure test. No use of this constraint in the
    # quadratic comparison. Here E=5/2 and d0=26/3.
    m1=r.sub(r.sub(row[1]["M"],**sol),d0=Q(26,3)*r.o)
    assert m1==Z*T*h*(3+18*r.g["b20"])
    pressure=r.sub(fixed["pp"],d0=Q(26,3)*r.o,b20=-Q(1,6)*r.o)
    assert pressure==r.o*(-Q(4,3))
    print("[t]M",m1,"forces pp",pressure)
    second=row[2]
    eq=second["N"]+(127*second["Q"]-56*T*second["C"]+2*second["M"])/15
    eq=r.sub(r.sub(eq,**sol),d0=Q(26,3)*r.o)
    assert not any(eq.derivative(k) for k in "X2 U2 T2 V dV B O".split())
    print("no second jets or opposite first amplitude")
    part=eq
    for i in range(1,5):
        part=part.derivative("Z")/i
    part=part.subs({"Z":0})
    print("[t^2 Z^4] combination",part)
    assert part==31*A*A/30


if __name__=="__main__":
    try:
        rows=reduced(raw(),width=4)
        for g in [Q(1,2),Q(-1)]:
            check(rows,g)
        print("PASS. Original double expansion gives the same obstruction.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
