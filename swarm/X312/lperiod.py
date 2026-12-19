"""Local period test for the L disk around any unit circle through R31."""
import sys
import traceback
from pathlib import Path
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X157'))
from disk import Disk

N,l,C,B,H,V=sp.symbols('N l C B H V')
P,e,f=sp.symbols("P e f")
u,v,U,W=sp.symbols("u v U W")
variables=[(C,B),(u,v),(U,W)]
rows=[(2,1),(3,2),(3,1)]


def red(a):
    p,q=sp.cancel(a).as_numer_denom()
    assert not q.has(l)
    return sp.expand(sp.rem(p,l*l+N,l)/q)


def extract():
    z=Disk('L',3)
    z.run()
    g={s:sp.Symbol(s) for s in z.names}
    base=dict(K=1,r=1,h=1,s=0,d=0,H13=H,H31=e*f-H,H22=-6*V+e*(1-P)/4,H04=V,f2=f,I=sp.S.Half,t0=-sp.S.Half)
    k=[1,C,u,U]
    y=[-sp.S.Half,B,v,W]
    ki=[1,-C,C**2-u,2*C*u-C**3-U]
    T=[dict(K=k[i],r=ki[i],t0=y[i]) for i in range(4)]
    T[0]=base
    for i in range(4):
        # x=K'/2K and s'=-1-2y/K.
        x=sum(j*l*k[j]*ki[i-j] for j in range(1,i+1))/2 if i else 0
        if i:T[i]['s']=red(2*l*sum(y[j]*ki[i-j] for j in range(i+1))/(N*i))
        for j in range(10):
            T[i]['p'+str(j)]=red(x*(i*l)**j)
            if j:T[i]['t'+str(j)]=red(y[i]*(i*l)**j)
    def series(poly):
        out=[sp.S.Zero]*4
        for powers,coef in poly.to_dict().items():
            a,b,c,d=sp.Rational(str(coef)),sp.S.Zero,sp.S.Zero,sp.S.Zero
            for name,p in zip(z.names,powers):
                if not p:continue
                x=base.get(name,g[name])
                y,t,r=(m.get(name,0) for m in T[1:])
                for j in range(p):
                    a,b,c,d=a*x,b*x+a*y,c*x+b*y+a*t,d*x+c*y+b*t+a*r
                if not (a or b or c or d):break
            for j,t in enumerate((a,b,c,d)):out[j]+=t
        return [red(a) for a in out]

    a,*fd=series(z.der["f2"])
    base["a"]=sp.solve(a,g["a"])[0]
    for i,b in enumerate(fd,1):T[i]["f2"]=red(-l*b.xreplace({g["a"]:base["a"]})/(N*i))
    sums=[series(z.rows[key]) for key in rows]
    for j in range(3):assert sums[j][0]==0
    linear=[w[1] for w in sums]
    for j,t in enumerate(linear):print("R",rows[j],"linear",sp.collect(t,[C,B]))
    m21=l*(C*(N-2*e)-4*B*(N+e))/N
    m32=B*(13*(N+e)/3-12*H*l/N)+C*(-N**2-3*N*e+N/6-24*V+5*e/3-6*H*l/N)
    assert not sp.cancel(linear[0]-m21) and not sp.cancel(linear[1]-m32)
    assert not sp.cancel(linear[2].coeff(l,0)+12*H*C)
    # A nonconstant linear mode forces H=0. The order-one coefficients are real up to phase.
    ans=[]
    for j in range(1,4):
        eq=[]
        for i,s in enumerate(sums):
            t=sp.cancel(s[j].subs(H,0)/(1 if i==1 else l))
            assert not t.has(l,f,H)
            eq.append(sp.expand(t))
        ans.append(eq)
    # At harmonics 2,3 the same linear map occurs on the new unknowns.
    for j in [2,3]:
        for i,t in enumerate(ans[j-1]):
            lin=ans[0][i].subs({C:variables[j-1][0],B:variables[j-1][1],N:j*j*N})
            assert not sp.cancel(t-t.subs(dict.fromkeys(variables[j-1],0))-(1 if i==1 else j)*lin)
    return ans


def special(data,regular):
    L,Q,T=data
    sub={C:1,B:(N-2*e)/(4*(N+e))} if regular else {C:0,B:1,e:-N}
    if regular:
        sub[V]=sp.factor(sp.solve(L[1].subs(sub),V)[0])
    else:
        assert not L[1].subs(sub)
    p=sp.factor(L[2].subs(sub))
    print("first pivot",sp.factor(p.diff(P)))
    sub[P]=sp.factor(sp.solve(p,P)[0])
    assert not any(sp.cancel(y.subs(sub)) for y in L)
    print("substitution",sub)
    if regular:
        assert not sp.cancel(sub[V]+(4*N**2+12*N*e-5*N+2*e)/96)
        assert not sp.cancel(sub[P]-(4*N**3+16*N**2*e+17*N**2+36*N*e**2+56*N*e+24*e**3-12*e**2)/(8*(N**2+N*e+3*e**2)))
    else:
        assert not sp.cancel(sub[P]+(N**2+3*N-12*V)/N)
    def specialize(eq):
        return [sp.factor(z.subs(sub)) for z in eq]
    def matrix(eq,X,Y):
        return sp.Matrix([[z.diff(X),z.diff(Y),z.subs({X:0,Y:0})] for z in specialize(eq)])
    M=matrix(Q,u,v)
    D=sp.factor(M[:2,:2].det())
    F=sp.factor(M.det())
    print("second pivot",D)
    if not regular:
        expr=sp.expand((F*N**2/3).subs(V,V+N**2/8))
        shifted=sp.Poly(expr.subs(N,N+4),N,V)
        assert all(t>0 for t in shifted.coeffs())
        print("physical exception N>=4 excluded by",expr)
    print("second numerator degrees N,e,V",[sp.degree(F.as_numer_denom()[0],j) for j in (N,e,V)],flush=True)
    pu=sp.factor(-M[:2,[2,1]].det()/D)
    pv=sp.factor(-M[:2,[0,2]].det()/D)
    Z=matrix(T,U,W)
    num=sp.factor(Z.det())
    assert not num.diff(u,2) and not num.diff(v,2) and not num.diff(u,v)
    G=sp.factor(num.subs({u:pu,v:pv}))
    print("third determinant terms",len(sp.expand(G.as_numer_denom()[0]).as_ordered_terms()),"denominator",G.as_numer_denom()[1])
    if not regular:
        base={N:1,V:sp.Rational(1,16)}
        m=M.subs(base)
        print("exceptional N=1 V=1/16 matrix",m)
        assert not m.det() and m[:,:2].rank()==2
        su,sv=sp.linsolve((m[:,:2],-m[:,2]),[u,v]).args[0]
        g1=sp.factor(num.subs(base).subs({u:su,v:sv}))
        print("exceptional third",g1)
        f1=sp.factor(F.as_numer_denom()[0].subs(N,1))
        gnew=sp.factor(G.as_numer_denom()[0].subs(N,1))
        assert sp.Poly(sp.gcd(f1,gnew),V).monic().as_expr()==V-sp.Rational(1,16)
        print("N=1 pivot and third possible only at V=1/16, checked separately")
        assert g1
    return D,F,G

def separate():
    M=sp.Symbol("M")
    vn=-(4*N**2+12*N*e-5*N+2*e)/96
    pn=(4*N**3+16*N**2*e+17*N**2+36*N*e**2+56*N*e+24*e**3-12*e**2)/(8*(N**2+N*e+3*e**2))
    E=(5-4*(N+M))/12
    assert not sp.cancel((vn-vn.subs(N,M)).subs(e,E))
    z=sp.cancel(((pn-pn.subs(N,M))/(N-M)).subs(e,E)).as_numer_denom()[0]
    assert sp.Poly(z,N,M,modulus=2).as_expr()==1
    print("two regular modes require polynomial of degree",sp.total_degree(z),"identically 1 modulo 2")
    ps=-(M**2+3*M-12*vn)/M
    p=(8*N-54)*M**2+(-8*N**2+39*N)*M+4*N**3-5*N**2
    assert not sp.cancel((pn-ps).subs(e,-M)-(N-M)*p/(8*M*(3*M**2-M*N+N**2)))
    h=-64*N**2+400*N+441
    assert not sp.expand(sp.discriminant(p,M)-N**2*h)
    assert h.subs(N,9)<0 and h.diff(N).subs(N,9)<0
    assert not any(sp.sqrt(h.subs(N,n)).is_integer for n in (1,4))
    print("regular plus lost pivot forces square discriminant",h,"at N=1,4",h.subs(N,1),h.subs(N,4),"negative from 9")
    # The smaller physical test when V >= e^2/8.
    bound=sp.expand(-96*(vn-e**2/8))
    assert sp.discriminant(bound,e)==-48*N**2+288*N+4
    print("physical regular inequality",bound,"<= 0 excludes N >= 9")


def main():
    separate()
    data=extract()
    for reg in (True,False):
        D,F,G=special(data,reg)
        var=e if reg else V
        fn,gn=F.as_numer_denom()[0],G.as_numer_denom()[0]
        if reg:
            for n in (1,4):
                first=sp.Poly(fn.subs(N,n),e)
                for z in (D,gn):
                    assert first.gcd(sp.Poly(z.subs(N,n),e)).degree()==0
                print("physical N",n,"regular second degree",first.degree(),"third degree",sp.degree(gn.subs(N,n),e),"coprime")
        for tag,poly in (("pivot",D),("third",gn)):
            out=sp.Poly(sp.resultant(fn,poly,var),N)
            print(tag,"resultant N degree",out.degree(),"rational roots",sp.ground_roots(out),flush=True)
            roots=[q for q in sp.ground_roots(out) if q.is_integer and q>0 and sp.sqrt(q).is_integer]
            assert not out.is_zero and (not roots or (not reg and roots==[1]))
    print("PASS. No single-mode lift for any square frequency on the unit circle.")

if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        print("FAIL. L periodic checks unfinished.")
        raise SystemExit(3)

