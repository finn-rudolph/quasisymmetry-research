"""The Z^4 t^2 and Z^5 t^2 equations of 28 on all six differential rows."""
import sys
import traceback
from weight import build,lower,g,ring,names,n,k,ki,osc,zero,Q,red,wgt


def transformed(f,w):
    out={}
    for m,c in f.to_dict().items():
        h=w-wgt(m)
        a=h-sum(i*int(m[names.index(s)]) for i,group in
                [(1,"a b a3 b3"),(2,"c d"),(3,"c3 d3")] for s in group.split())
        assert a>=0 and h>=a
        if a>=3 or h>=6:continue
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
    t,Z,j,T,x3,x4,u4,v4,log,x5,h,A=[g[s] for s in "u v g50 g41 g32 g23 g14 g05 I6 pp4 j2 j4".split()]
    inv=g["ni"]
    rules=[t**3,Z**6,n*inv-1,j*j+1,T*T+1]
    def mod(f):
        for r in rules:f%=r
        return f
    def dt(f):
        return mod(t*f.derivative("u")+alpha*Z*f.derivative("v")+f.derivative("I6"))
    u5,v5,h5=[g[s] for s in "P9 P8 T8".split()]
    U=2*T*inv*t*Z/3-A*t*Z**2/2+t**2*(Z**4*(u4+2*T*h*log/3)+Z**5*(u5+2*T*h5*log/3))
    X=1+2*inv*T*t*Z+t**2*(Z**3*x3+Z**4*x4+Z**5*x5)
    V=T-2*inv*t*Z/3-T*A*t*Z**2/2+t**2*(Z**4*(v4+h*log)+Z**5*(v5+h5*log))
    alpha=X-U-1
    mp=dict(g)
    for i in range(10):
        mp["P"+str(i)]=mod((j*n)**(i+1)*U)
        mp["T"+str(i)]=mod((j*n)**i*V)
        U=dt(U)
        V=mod(dt(V)-(alpha+1)*V)
    mp.update(x=j*n*X,a=j*n*A,b=-n*A,b20=zero-Q(1,6),b02=zero+Q(7,3),b11=zero,c21=zero,
              c30=g["c12"]+Q(17,2),pp=zero-Q(4,3))
    mp.update(c=zero,d=zero,a3=zero,b3=zero,c3=zero,d3=zero)
    powers={}
    for name in names:
        y=zero+1
        for jj in range(1,1+max(f.degrees()[names.index(name)] for f in ts.values())):
            y=mod(y*mp[name])
            powers[name,jj]=y
    def ev(f):
        out=zero
        for mm,c in f.to_dict().items():
            val=zero+c
            for name,jj in zip(names,mm):
                if jj:
                    val=mod(val*powers[name,jj])
                    if not val:break
            out+=val
        return out
    def coeff(f,d):
        out=f.derivative("u").derivative("u")/2
        for i in range(1,d+1):
            out=out.derivative("v")/i
        return out.subs({"v":0,"u":0})
    vals={}
    for s,f in ts.items():
        z=ev(f)
        if s in "QCM":z=mod(-inv**2*z)
        if s=="N":z=mod(j*inv**3*z)
        vals[s]=z
    U=mod(-j*inv*mp['P0'])
    V0=mp['T0']
    V1=mod(-j*inv*mp['T1'])
    mq=12*U*V0+15*V0-9*V1
    mc=-8*(U+1)
    vals["B"]=mod(vals["B"]-Z*A*2*n**5/5*(mq*vals["Q"]+mc*vals["C"]))
    block={}
    for i in [4,5]:
        rows={s:coeff(f,i) for s,f in vals.items()}
        for s,z in rows.items():
            print("Z^"+str(i)+" t^2",s,z,flush=True)
            assert not z.derivative(str(log))
        block[i]=rows
    # Solve the constant, including the generalized homogeneous column at rate two.
    for i,pivots in [(4,[x4,u4,h]),(5,[x5,u5,h5])]:
        rows=block[i]
        env=dict(g)
        for pivot in pivots:
            slot=next(s for s in "QCMN" if rows[s].derivative(str(pivot)))
            den=rows[slot].derivative(str(pivot))
            unit=den.subs({str(T):0})
            if not unit:unit=-T*den.derivative(str(T))
            else:unit=den
            rem=mod(unit*den)
            assert len(rem)==1 and max(rem.degrees())==0
            deninv=unit/rem.to_dict()[(0,)*len(names)]
            env[str(pivot)]=-mod(deninv*rows[slot].subs({str(pivot):0}))
            for s in rows:rows[s]=mod(rows[s].compose(*(env[v] for v in names)))
            for key in pivots:
                env[str(key)]=mod(env[str(key)].compose(*(env[v] if v==str(pivot) else g[v] for v in names)))
        for s,f in rows.items():
            if f:print("post",i,s,f)
        assert not mod(rows["A"]+3*n**3*rows["N"])
        assert not mod(rows["B"]-9*n**4*rows["N"])
        prev=x3 if i==4 else x4
        expected=mod(-16*n*T*A*prev/225+(151*A**2/150 if i==4 else zero))
        assert rows["N"]==expected
        sub=dict(g)
        sub[str(prev)]=mod(-453*inv*T*A/32 if i==4 else zero)
        assert not mod(rows["N"].compose(*(sub[v] for v in names)))
        x=mod(env[str(pivots[0])].compose(*(sub[v] for v in names)))
        hs=mod(env[str(pivots[2])].compose(*(sub[v] for v in names)))
        print("solution at degree",i,"x",x,"log",hs)
        assert x==(33*A**2/128 if i==4 else zero)
        assert hs==(31*T*A**2/28 if i==4 else zero)
    print("PASS. Degree four and five obstruction. The two lowered extra rows give multiples of the fourth.")

if __name__=="__main__":
    try:test()
    except Exception:
        traceback.print_exc()
        print("FAIL. Second weight comparison unfinished.")
        sys.exit(3)
