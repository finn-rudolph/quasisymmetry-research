"""Direct Z^2 t equations at the two remaining first-wave speeds.

No indicial columns and no adjustment of the order-zero oscillator.
The disk exporter and lifting through weights six and five are shared.
"""
import traceback
import sys
from weight import build,lower,g,ring,names,n,k,ki,osc,zero,Q,red,wgt


def transformed(f,w):
    out={}
    for m,c in f.to_dict().items():
        h=w-wgt(m)
        a=h-sum(i*int(m[names.index(s)]) for i,group in
                [(1,"a b a3 b3"),(2,"c d"),(3,"c3 d3")] for s in group.split())
        assert a>=0 and h>=a
        if a>=2 or h>=3:continue
        m=list(m)
        m[2]=m[3]=0
        m[0]=a # t
        m[1]=h # Z
        idx=tuple(m)
        out[idx]=out.get(idx,0)+c
    return ring.from_dict(out)


def test():
    tab=lower(build())
    weights=dict(zip("QCMNAB",(2,3,2,4,4,4)))
    ts={s:transformed(f,weights[s]) for s,f in tab.items()}
    for value in [-1,Q(1,2)]:
        print("g",value,flush=True)
        t,Z,j,T,a1,a2,v1,v2,d,A=[g[s] for s in "u v g50 g41 g32 g23 g14 g05 I6 pp4".split()]
        inv=g["ni"]
        rules=[t*t,Z**3,n*inv-1,j*j+1,T*T-value]
        def mod(f):
            for r in rules:f%=r
            return f
        def dt(f):
            # The coefficient of Z d_Z is defined below.
            return mod(t*f.derivative("u")+alpha*Z*f.derivative("v"))
        U=t*(Z*a1+Z**2*a2)
        X=1+2*inv*T*t*Z
        V=T+t*(Z*v1+Z**2*v2)
        alpha=X-U-1
        mp=dict(g)
        for i in range(10):
            mp["P"+str(i)]=mod((j*n)**(i+1)*U)
            mp["T"+str(i)]=mod((j*n)**i*V)
            U=dt(U)
            V=mod(dt(V)-(alpha+1)*V)
        E=-Q(1,2)-3*value
        C=(58*value**2+8*value+1)*Q(1,6)
        mp.update(x=j*n*X,a=j*n*A,b=-n*A,b02=g["b20"]+E,b11=zero,c21=zero,
                  c30=g["c12"]+C,pp=2+2*E-2*g["b20"]-d)
        # Degree-two forcing is allowed. Only its leading polarization occurs here.
        mp.update(c=j*n**2*g["c"],d=-n**2*g["c"])
        rows={s:mod(f.compose(*(mp[x] for x in names))) for s,f in ts.items()}
        for s,f in rows.items():
            assert not f.subs({"u":0}),(s,"constant",f.subs({"u":0}))
        def coeff(f,d):
            out=f.derivative("u")
            for i in range(1,d+1):
                out=out.derivative("v")/i
            return out.subs({"v":0,"u":0})
        env=dict(g)
        def app(f):return mod(f.compose(*(env[x] for x in names)))
        for i,b,c in [(1,a1,v1),(2,a2,v2)]:
            E1,E2=[app(coeff(rows[s],i)) for s in ("Q","C")]
            a0,b0,a3,b3=[z.derivative(str(q)) for z in [E1,E2] for q in (b,c)]
            det=mod(a0*b3-b0*a3)
            print("  degree",i,"unscaled QC determinant",det)
            assert det==2*n**4
            f0,g0=[p.subs({str(b):0,str(c):0}) for p in (E1,E2)]
            env[str(b)]=mod((b0*g0-b3*f0)*inv**4/2)
            env[str(c)]=mod((a3*f0-a0*g0)*inv**4/2)
        assert not app(rows["Q"]) and not app(rows["C"])
        for s in "MNAB":
            eq=app(coeff(rows[s],2))
            print("  Z^2 t",s,eq)
            assert eq==zero
        print("  degree one (U,T) response",env[str(a1)],env[str(v1)])
        assert env[str(a2)]==value*A/2
        assert env[str(v2)]==value*T*A/2
        print("  (U,T) response",env[str(a2)],env[str(v2)])
    print("PASS. Direct substitution with free growing amplitude. Both signs of each spin.")

if __name__=="__main__":
    try:test()
    except Exception:
        traceback.print_exc()
        print("FAIL. Direct lowering comparison unfinished.")
        sys.exit(3)
