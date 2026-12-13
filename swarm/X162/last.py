"""X162. Last two residues via extraction of only the necessary weights.

Keep the opposite first polarization and an arbitrary degree-two term
for the growing one. Test whether the last contradiction really needs
the first-order M,N profile solves.
"""
from flint import fmpq as Q
import traceback
from cartesian import raw,reduced
from series import Ring

cap=dict(Q=2,C=3,M=2,N=4)
weights={f"{a}{i}":int(a=="T") for a in "PT" for i in range(10)}
weights.update(x=0,a=1,b=1,c=2,d=2,a3=1,b3=1,c3=3,d3=3)


def test(tab,g2):
    r=Ring("J T X1 X2 V U2 T1 T2 A Am A2 B B2 F W d0")
    j,T,x1,x2,V,u2,t1,t2,A,am,a2,B,b2,F,W,d0=r.get("J T X1 X2 V U2 T1 T2 A Am A2 B B2 F W d0")
    n,ni=r.n,r.h
    r.rules[0:0]=[j*j+1,T*T-g2]
    E=-Q(1,2)-3*g2
    C=(58*g2*g2+8*g2+1)/6
    mp=dict(b11=r.z,c21=r.z,b02=r.g["b20"]+E,c30=r.g["c12"]+C,
            pp=2+2*E-2*r.g["b20"]-d0,I2=W*ni)
    eq={k:r.scaled(tab[k],p,weights,2,mp,Q(1)) for k,p in cap.items()}
    # Coefficients of ((X-U) H d/dH)X-X^2+1-H^4+2 H T/n.
    p1=r.solve(x1-2*x1+2*T*ni,"X1")
    p2=r.solve(2*x2+(p1-V)*p1-2*x2-p1**2+2*ni*t1,"T1")
    assert p1==2*T*ni and p2==T*V
    start=[r.o,p1,x2]
    u=[r.z,V,u2]
    t=[T,p2,t2]
    rate=[a-b for a,b in zip(start,u)]
    def deriv(f,shift):
        return [r.trim(sum((rate[m-i]*(i-shift)*f[i] for i in range(m+1)),r.z))
                for m in range(3)]
    def scale(q,z):
        return [r.trim(z*v) for v in q]
    jets={"x":scale(start,j*n)}
    for i in range(10):
        jets["P"+str(i)]=scale(u,(j*n)**(i+1))
        jets["T"+str(i)]=scale(t,(j*n)**i)
        u,t=deriv(u,0),deriv(t,1)
    # A2 remains arbitrary. Am has opposite sine ratio.
    jets["a"]=scale([A,A*rate[1],a2+am],j*n)
    jets["b"]=scale([A,A*rate[1],a2-am],-n)
    jets["c"]=scale([B,2*B*rate[1],b2],j*n*n)
    jets["d"]=scale([B,2*B*rate[1],b2],-n*n)
    jets["c3"]=scale([F,3*F*rate[1],r.z],j*n**3)
    jets["d3"]=scale([F,3*F*rate[1],r.z],-n**3)
    # No index-one cubic or unknown second correction to the third pair can enter.
    assert not any("a3" in sig or "b3" in sig or
                   (loss==0 and ("c3" in sig or "d3" in sig))
                   for arr in eq.values() for loss,sig,_ in arr)
    def at(m):
        return {name:r.trim(z*(-j*ni)**(3 if name=="N" else 2))
                for name,z in r.evaluate(eq,jets,m).items()}
    print("g",g2)
    assert not any(at(0).values())
    first=at(1)
    s=r.solve(first["Q"],"V")
    c=r.sub(first["C"],V=s)
    print("V from first Q",s,"C after substitution",c)
    if g2>0:
        assert c==-B/2-ni/8
        return
    assert c==-B/2+(3*d0/4-Q(13,2))*ni
    assert s==2*T*ni*(9-d0)-A/2
    # B vanishes by the two powers of the initial Z. Keep b20 and F
    # free here. Reality and transport remove the full second pair.
    second={name:r.sub(z,V=s,B=r.z,B2=r.z) for name,z in at(2).items()}
    before=r.trim(second["N"]+(127*second["Q"]-56*T*second["C"]+2*second["M"])/15)
    print("X2 before solving d0",before.derivative("X2"))
    value=r.solve(c.subs({"B":0}),"d0")
    assert value==Q(26,3)
    out=r.sub(before,d0=value)
    free="Am A2 B B2 X1 X2 V U2 T1 T2"
    for v in free.split():
        assert not out.derivative(v), (v,out.derivative(v))
    print("cancelled coefficients",free)
    # Group by Z-residue power. Unassigned profile variables have weight zero.
    power={}
    for mon,coeff in out.to_dict().items():
        w=mon[r.names.index("A")]+3*mon[r.names.index("F")]
        power.setdefault(w,{})[mon]=coeff
    part=r.ctx.from_dict(power[2])
    print("surviving weights",sorted(power),"weight two",part)
    assert part==31*A*A/30
    print("No restriction imposed on b20 or the cubic F in this check.")


if __name__=="__main__":
    try:
        tab=reduced(raw(),width=4)
        for g2 in [Q(1,2),Q(-1)]:
            test(tab,g2)
        print("PASS. First resonance excludes both remaining states.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
