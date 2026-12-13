"""Test leading coefficient identities on P^2+T^2=d k^2, T=t constant."""
from jet import export,group
import sympy as sp

def cone(mmax=3):
    r,rows=export(free=True,mmax=mmax)
    g=r.g
    p,t,n,ni,k,ki,Z=(g[name] for name in "p T0 nu ni k ki p9".split())
    scale=t*(t*t-4*n*n)*ni/8
    # ki^2 now means Z^-1. x=p/2+n*d*p/(t Z)
    x=p/2+p*(t*t-4*n*n)*ki**2/8
    w=p*p/2+3*t*t/8+n*n/2
    # sub on p jets before adjoining p^2=Z-t^2
    mp=dict(g)
    mp.update(x=x,w=w)
    for i in range(1,11):mp[f"T{i}"]=r.zero
    for i in range(2,9):
        w=w.derivative(r.idx["p"])*mp["w"]
        mp["j" if i==2 else f'p{i}']=w
    r.rules=[p*p+t*t-Z,ki**2*Z-1,ni*n-1]
    # D=2-4b20+2b02-pp, E=-1+2b20-4b02-pp
    D,E,B,pp=(g[s] for s in ["T9","T10","b11","pp"])
    mp['b20']=(3-2*D-E-3*pp)/6
    mp['b02']=(-D-2*E-3*pp)/6
    assert r.red(2-4*mp['b20']+2*mp['b02']-pp-D)==0
    assert r.red(-1+2*mp['b20']-4*mp['b02']-pp-E)==0
    def image(f):
        deg=f.degrees()
        assert deg[r.idx["pi"]]<=0 and deg[r.idx["p9"]]<=0
        out=r.zero
        m=deg[r.idx["k"]]//2
        for i,part in group(r,f,k=1,ki=-1).items():
            assert i%2==0
            u=part/(k**i if i>=0 else ki**(-i))
            a=r.red(u.compose(*[mp[s] for s in r.names]))
            out+=r.red(a*scale**(m-i//2)*(Z**(i//2) if i>=0 else ki**(-i)))
        return r.red(out)
    t,n,D,E,B,u,I,p=sp.symbols("t n D E B u I p")
    j,c,d,J=sp.symbols("j c d J")
    env=dict(T0=t,nu=n,ni=1/n,T9=D,T10=E,b11=B,pp=u,I2=I,p=p,c30=c,c12=d,j2=j,I4=J)
    result={}
    for name in ["Q2","C32","Q3","C42","C43","Q4"]:
        if name not in rows: continue
        z=image(rows[name])
        print(name,len(z),"terms before imposing lower constraints",flush=True)
        result[name]={}
        for idx,v in group(r,z,p9=2,ki=-1,p=1).items():
            if name in ["C42","C43","Q4"] and idx<=4:continue
            assert v.degrees()[r.idx["p"]]<=1 and v.degrees()[r.idx["k"]]<=0
            result[name][idx]=sp.sympify(str(v),locals={**env,"p":1,"p9":1,"ki":1})
    return result

t,n,D,E,B,u,I,p=sp.symbols("t n D E B u I p")
j,c,d,J=sp.symbols("j c d J")
r,b,z=sp.symbols("r b z")
def remove(pol,total_degree):
    total=0
    for (i,l,w),e in sp.Poly(pol,I,t,n).terms():
        j=(total_degree-i-l-w)//2
        a=(w-j)//2
        assert 2*j==total_degree-i-l-w and 2*a==w-j and min(a,j)>=0
        total+=e*r**i*z**a*b**j
    return total

def low(rows):
    # c03=c21 follows from the odd C32 row after Q2
    U,V=sp.symbols("c03 c21")
    subs={}
    residuals=[]
    needed=[D,B,E,u,d,V,c,J,j]
    unknown=set(needed+[U])
    allowed={t,n,t-2*n,t+2*n,2*n-t,2*n+t}
    def strip(poly):
        num,den=sp.fraction(poly)
        assert all(g in allowed for g,_ in sp.factor_list(den)[1]),den
        fac=[(g,l) for g,l in sp.factor_list(num)[1] if g not in allowed]
        return sp.prod(g**m for g,m in fac)
    for name in ["Q2","C32","Q3"]:
        for i,a0 in rows[name].items():
            a=sp.factor(a0.xreplace(subs))
            if not a:continue
            variables=[s for s in needed if s in a.free_symbols]
            if variables:
                l=variables[0]
                b1=sp.factor(sp.diff(a,l))
                assert strip(b1)==1 and b1 and l not in b1.free_symbols
                sol=sp.factor(-a.subs({l:0})/b1)
                assert strip(sp.fraction(sol)[1])==1
                print(name,i,"solve",l,"pivot",b1,flush=True)
                subs={old:val.xreplace({l:sol}) for old,val in subs.items()}
                subs[l]=sol
            else:
                assert not (unknown & a.free_symbols)
                h=strip(a)
                if any(sp.rem(h,H,I,t,n)==0 for H in residuals):continue
                print(name,i,"residual",h,flush=True)
                residuals.append(h)
    assert len(residuals)==3 and all(s in subs for s in needed)
    assert subs[V]==U
    assert all(U not in v.free_symbols for k,v in subs.items() if k!=V)
    assert rows["C42"][8].free_symbols.isdisjoint({U,V})
    # c03=c21 can both be set to zero
    subs[U]=sp.S.Zero
    subs={l:sol.subs({U:0}) for l,sol in subs.items()}
    return [remove(g,D) for g,D in zip(residuals,[4,6,8])],subs

from flint import arb,ctx,fmpq as rat
def ev(f,values):
    if f in values:return values[f]
    if f.is_Rational: return arb(rat(int(f.p),int(f.q)))
    if f.is_Add:return sum(ev(a,values) for a in f.args)
    if f.is_Mul:
        v=arb(1)
        for a in f.args:v*=ev(a,values)
        return v
    if f.is_Pow and f.exp.is_Integer:return ev(f.base,values)**int(f.exp)
    raise ValueError(f)

def decide():
    ctx.prec=512
    rows=cone(4)
    (P,Q,H),sols=low(rows)
    lift=sp.cancel(sp.together(rows["C42"][8].xreplace(sols)))
    lower=sp.cancel(sp.together(rows["Q3"][4].xreplace(sols)))
    scale=t*(t*t-4*n*n)/(8*n)
    # The factors used here reflect multiplying the Laurent rows by scale**m.
    # C42 has max k power 6, Q3 has max k power 4.
    obstruction=sp.cancel((lift-7*lower/(10*n))*160*n/scale)
    assert sp.cancel(obstruction-(5247*scale**2+2152*scale-80))==0
    print("C42[8] minus 7 Q3[4]/(10 n) =",sp.factor(lift-7*lower/(10*n)),flush=True)
    B1=sp.solve(P,b)[0]
    assert sp.diff(P,b)!=0 and not sp.diff(P,b).free_symbols
    Q,H=[sp.fraction(sp.cancel(e.subs(b,B1)))[0] for e in (Q,H)]
    res=sp.resultant(Q,H,r)
    print("resultant",sp.factor(res),flush=True)
    G=sp.Poly(sp.cancel(res/((4*z-1)**2*(4*z+7)**2)),z).primitive()[1]
    assert G.degree()==21 and G.gcd(G.diff()).degree()==0
    L=sp.subresultants(Q,H,r)[-2]
    A=sp.Poly(sp.diff(L,r),z)
    assert G.gcd(A).degree()==0
    Y=sp.Poly(-L.subs(r,0),z)
    R=sp.Poly((Y*sp.invert(A,G)).rem(G),z)
    for H1 in [Q,H]:
        test=sp.Poly(0,z,domain=sp.QQ)
        for coeff in sp.Poly(H1,r).all_coeffs():
            test=(test*R+sp.Poly(coeff,z,domain=sp.QQ)).rem(G)
        assert test.is_zero
    print("exact RUR reconstruction OK",flush=True)
    bpoly=sp.Poly(B1.subs(r,R.as_expr()),z,domain=sp.QQ).rem(G)
    v=sp.Poly(1-4*z,z,domain=sp.QQ)
    witness=5247*v**2+2152*v*8*bpoly-80*64*bpoly**2
    assert G.gcd(witness).degree()==0
    print("C42 obstruction coprime on degree-21 component over Q",flush=True)
    realroots=G.intervals(eps=sp.Rational(1,10**115))
    assert sum(m for _,m in realroots)==G.count_roots(-sp.oo,sp.oo)
    count=0
    for (lo,hi),m in realroots:
        if hi<0:continue
        assert lo>0 and m==1
        Z=ev(lo,{})+arb(0,ev(hi-lo,{}))
        R0=ev(R.as_expr(),{z:Z})
        B0=ev(B1,{z:Z,r:R0})
        d0=(1-4*Z)/(8*B0)
        print("real",Z.str(12),R0.str(12),B0.str(12),"scale",d0.str(12),flush=True)
        if d0<0:continue
        assert d0>0
        count+=1
        for sign in [-1,1]:
            T=sign*(Z/B0**2).sqrt().sqrt()
            N=B0*T**3
            vals={n:N,t:T,I:R0*T}
            vals.update({s:ev(expression,vals) for s,expression in sols.items()})
            print("physical",[(str(k),v.str(12)) for k,v in vals.items()],flush=True)
            obstruction=ev(rows["C42"][8],vals)
            print("scaled C42[Z^4]",obstruction.str(40),flush=True)
            assert abs(obstruction)>125 and abs(obstruction)<126
    assert count==1
    print("CONE_REAL_STURM_INTERVAL_PASS")

if __name__=='__main__':decide()
