"""Linearized periodic test at a rotational rank-one circle, mixed cubic."""
import sys
import traceback
import sympy as sp

sys.path.insert(0,"swarm/X157")
from disk import Disk


def run():
    z = Disk('L',4)
    z.run()
    g = {n:sp.Symbol(n) for n in z.names}
    N, w, B, l, C, D = sp.symbols("N w B l C D")
    I = w/2
    t = dict(K=w,r=1/w,s=sp.S.Zero,h=1,d=sp.S.Zero,t0=-I,I=I)
    modes = dict(K=w,r=-1/w,s=(1+2*B)*l/(N*w),f2=C,f3=D)
    for i in range(10):
        t['p'+str(i)] = 0
        if i:
            t['t'+str(i)] = 0
        modes['p'+str(i)] = l**(i+1)/2
        modes['t'+str(i)] = l**i*w*B

    def linear(poly):
        base,jet = sp.S.Zero,sp.S.Zero
        for powers,c in poly.to_dict().items():
            a,b = sp.Rational(str(c)),sp.S.Zero
            for n,p in zip(z.names,powers):
                if not p:
                    continue
                wi,di = t.get(n,g[n]),modes.get(n,0)
                a,b = a*wi**p,b*wi**p+a*p*di*wi**(p-1)
                if not a and not b:
                    break
            base += a
            jet += b
        return sp.factor(base),sp.factor(sp.rem(jet,l*l+N*w,l))

    vals = {}
    lin = {}
    for key,name,amp in [((2,0),"a",C),((2,1),None,None),((3,0),"H40",D),
                         ((3,1),"H31",None),((3,2),"H22",None),
                         ((4,3),"H05",None),((4,2),"H14",None),
                         ((4,1),"H41",None),((4,0),"H50",g['f4'])]:
        m,j=key
        eq,jet = linear(z.rows[key] if j else z.der['f'+str(m)])
        if name:
            eq = eq.xreplace(vals)
            piv = eq.diff(g[name])
            sol = sp.factor(-eq.subs(g[name],0)/piv)
            assert not sp.cancel(eq.subs(g[name],sol))
            vals[g[name]] = sol
            print('base',key,'pivot on',name,sp.factor(piv))
        else:
            assert eq==0
        jet = sp.cancel(jet.xreplace(vals))
        if amp:
            # 1/l=-l/(N*w)
            jet = jet.as_numer_denom()
            assert not jet[1].has(l)
            sol = sp.factor(sp.rem(-l*jet[0],l*l+N*w,l)/jet[1]/N/w)
            vals[amp] = sol
        else:
            p,q = jet.as_numer_denom()
            assert not q.has(l)
            eq = sp.factor(sp.rem(p,l*l+N*w,l)/q)
            print('linear',key,len(sp.expand(eq).as_ordered_terms()),'terms')
            lin[key] = eq
    wK=z.K
    # Identification of the mixed physical backgrounds in vcircle.md.
    assert z.diff(z.rows[4,2],"H32")==6*wK
    print("Alternative R42 pivot on H32 for symmetric backgrounds",6*wK)
    H13,H04,H22,e,P = (g[n] for n in ('H13','H04','H22','e','P'))
    # Odd and even parts separate as all coefficients are real and l is imaginary.
    solB = sp.solve(lin[2,1],B)[0]
    v = sp.solve(lin[3,2].subs({B:solB,H13:0}),H04)[0]
    print("B",solB,"V diff",sp.factor(v-e**2/8))
    R = lin[3,1].subs(H22,vals[H22]).subs({B:solB,H13:0,H04:v})
    print('V diff at w=1',sp.factor((v-e**2/8).subs(w,1)))
    print("P coefficient",sp.factor(R.diff(P)))
    point = {w:1,N:4,e:-2}
    for v0 in [solB,v,sp.solve(R,P)[0]]:
        print("at point",sp.factor(v0.subs(point)))
    trial = {**point,B:solB.subs(point),H04:v.subs(point),P:sp.solve(R,P)[0].subs(point),H13:0,g["H23"]:0,g["f2"]:0,g["P1"]:0}
    print("remaining")
    q = {H13:0,g["H23"]:0,g["f2"]:0,g["f3"]:0,g["P1"]:0}
    out=[]
    for key in [(4,3),(4,2),(4,1)]:
        r=sp.cancel(lin[key].xreplace(vals).xreplace(vals).xreplace(q))
        r=sp.cancel(r/l) if key[1]!=2 else r
        print(key,sp.factor(r.subs(trial)))
        assert not r.has(l)
        assert not r.has(C,D)
        out.append(sp.cancel(r.subs(B,solB)))
    a0,h0 = g["A1"], g["H32"]
    rows = sp.Matrix([[r.diff(a0),r.diff(h0),r.subs({a0:0,h0:0})] for r in out])
    for key in [(0,1),(1,2),(0,2)]:
        print("pivot",key,sp.factor(rows.extract(key,[0,1]).det()))
    aug = sp.factor(rows.det())
    print("terms in det",len(sp.expand(aug.as_numer_denom()[0]).as_ordered_terms()),flush=True)
    red = sp.factor(aug.subs(H04,v))
    print("degree P",sp.degree(red.as_numer_denom()[0],P))
    red = sp.factor(sp.cancel(red.subs(P,sp.solve(R,P)[0])))
    for i,r in enumerate(out):
        assert not sp.cancel(r-rows[i,0]*a0-rows[i,1]*h0-rows[i,2])
    chosen = {e:-N*w**2/2}
    rat = sp.cancel(red.subs(chosen))
    print("e=-N w^2/2. Fourth compatibility",rat)
    print("At zero, leading coefficient",sp.cancel(rat/w**3).subs(w,0))
    assert sp.cancel(rat/w**3).subs(w,0) == 6-3*N
    h=sp.Symbol("h")
    hi = sp.factor(rat.subs(w,1/(N-2)))
    print("At upper end",hi)
    assert sp.cancel(hi*2*(N-2)**8*(4*N-7)/N).subs(N,4+h).expand() == (
        51*h**4+926*h**3+4580*h**2+8489*h+4976)
    assert sp.cancel((v-e**2/8).subs(chosen)-N*w**3*(2+(5-N)*w-w**2)/96)==0
    assert sp.cancel(rows[:2,:2].det()-e*w**3*(2*w+1)/(N*w**2+e))==0
    assert sp.cancel(R.diff(P)/l+2*(N**2*w**3+N*e*w**2+3*e**2)/(N*w*(N*w**2+e)))==0
    assert sp.cancel(lin[3,2].diff(H04))==-24/w
    print("Verified signs, pivots, and quartic remainder.")
    # A unit-circle example, at an algebraic parameter.
    unit=sp.factor(red.subs({w:1,N:4}))
    print("Unit circle at N=4",unit)
    low,high=-sp.Rational(14,11),-sp.Rational(19,15)
    assert unit.subs(e,low)*unit.subs(e,high)<0
    for et in (low,high):
        assert (v-e**2/8).subs({w:1,N:4,e:et})>0
    print("Unit circle. Interior root for e in",low,high)
    print("PASS. Linearized equations through degree four.")

if __name__=="__main__":
    try:
        run()
    except Exception:
        traceback.print_exc()
        print("FAIL. Mixed periodic calculation unfinished.")
        sys.exit(3)
