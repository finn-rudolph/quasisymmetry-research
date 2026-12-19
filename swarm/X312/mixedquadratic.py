"""Quadratic obstruction to the single-mode mixed L deformation at a circle."""
import sys
import traceback
import sympy as sp

sys.path.insert(0,"swarm/X157")
from disk import Disk


def run():
    z=Disk('L',3)
    z.run()
    g = {n:sp.Symbol(n) for n in z.names}
    N,w,B,l,u,v = sp.symbols("N w B l u v")
    P,e,H22,V = (g[n] for n in ('P','e','H22','H04'))
    K0=dict(K=w,r=1/w,h=1,s=0,d=0,H13=0,H31=0,f2=0,I=w/2,t0=-w/2)
    d=dict(K=w,r=-1/w,s=(1+2*B)*l/(N*w))
    d2=dict(K=w*u,r=(1-u)/w,s=(u+2*v-1-2*B)*l/(2*N*w))
    for j in range(10):
        K0['p'+str(j)]=0
        if j: K0['t'+str(j)]=0
        d['p'+str(j)]=l**(j+1)/2
        d['t'+str(j)]=w*B*l**j
        d2['p'+str(j)]=l*(u-sp.S.Half)*(2*l)**j
        d2['t'+str(j)]=w*v*(2*l)**j

    def red(f):
        f=sp.cancel(f)
        p,q=f.as_numer_denom()
        assert not q.has(l)
        return sp.factor(sp.rem(p,l*l+N*w,l)/q)

    def series(poly):
        out=[sp.S.Zero]*3
        for powers,coef in poly.to_dict().items():
            a,b,c=sp.Rational(str(coef)),sp.S.Zero,sp.S.Zero
            for n,p in zip(z.names,powers):
                if not p: continue
                wi,di,qi=K0.get(n,g[n]),d.get(n,0),d2.get(n,0)
                for _ in range(p):
                    a,b,c=a*wi,b*wi+a*di,c*wi+b*di+a*qi
                if not (a or b or c): break
            for i,r in enumerate((a,b,c)):
                out[i]+=r
        return [red(a) for a in out]

    a,b,c=series(z.der["f2"])
    K0["a"]=sp.solve(a,g["a"])[0]
    d["f2"]=red(-l*b.xreplace({g["a"]:K0["a"]})/(N*w))
    d2["f2"]=red(-l*c.xreplace({g["a"]:K0["a"]})/(2*N*w))
    K0["H22"]=-6*V/w**2+e*(1-P)/4
    linear,quadratic=[],[]
    for key in [(2,1),(3,2),(3,1)]:
        a,b,c=series(z.rows[key])
        assert a==0
        odd=key[1]==1
        b,c=map(sp.cancel,(b/l,c/l)) if odd else (b,c)
        assert not b.has(l)
        assert not c.has(l)
        linear.append(b)
        quadratic.append(c)
    sol={}
    for eq,pivot in zip(linear,[B,V,P]):
        sol[pivot]=sp.factor(sp.solve(eq.subs(sol),pivot)[0])
    rows=sp.Matrix([[r.diff(u),r.diff(v),r.subs({u:0,v:0})] for r in quadratic])
    for i,r in enumerate(quadratic):
        assert sp.cancel(rows[i,0]*u+rows[i,1]*v+rows[i,2]-r)==0
    print("Reconstructed three linear rows and the second harmonic separately.")
    det=sp.factor(rows.det())
    print("Numerator terms before pivots",len(sp.expand(det.as_numer_denom()[0]).as_ordered_terms()))
    for subs in [{w:1,N:4},{e:-N*w**2/2}]:
        f=det.subs(subs)
        for t in (B,V,P):
            f=sp.cancel(f.subs(t,sol[t].subs(subs)))
        f=sp.factor(f)
        print("Case",subs)
        print("second harmonic augmented determinant",f)
        if w in subs:
            quartic=24*e**7+442*e**6+3399*e**5+12449*e**4+28765*e**3+44262*e**2+56144*e+35904
            assert sp.gcd(f.as_numer_denom()[0],quartic)==1
            print("No quadratic lift at any of the unit-circle roots.")
            for key in (-2,):
                print("at e",key,f.subs(e,key))
                assert f.subs(e,key)!=0
        else:
            quartic=(32*N**2*w**4+88*N**2*w**3-4*N**2*w**2-24*N**2*w
                     -366*N*w**5-905*N*w**4-638*N*w**3-11*N*w**2+100*N*w+24*N
                     +548*w**6+1708*w**5+1903*w**4+417*w**3-328*w**2-216*w-48)
            num=sp.Poly(sp.expand(f.as_numer_denom()[0]),w)
            num=num.exquo(sp.Poly(w**min(k[0] for k,c in num.terms()),w))
            result=sp.factor(sp.resultant(num.as_expr(),quartic,w))
            assert result!=0
            print("eliminate w, degree in N",sp.degree(result,N))
            print("rational roots",sp.ground_roots(result,N))
            assert all(v0<4 or v0.q!=1 for v0 in sp.ground_roots(result,N))
            print("No quadratic lift in the any-frequency family.")
    print("PASS. Exact second harmonic obstruction.")


if __name__=="__main__":
    try:
        run()
    except Exception:
        traceback.print_exc()
        print("FAIL. Quadratic periodic calculation unfinished.")
        sys.exit(3)
