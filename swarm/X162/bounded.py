"""X162. Exact bounded-speed comparisons derived from the Cartesian disk.

Use V_i = H*(D/(j n))^i Y as independent jets before specifying
a clock limit. Include T*=0 without dividing by a spin.
"""
import traceback
import sympy as s
from cartesian import raw,reduced,osc,names
from faces import terms,degree

X,n,T,h,z,R,S,G = s.symbols("X n T h z R S G")
B,E,d,F,C0,W = s.symbols("B E d F C0 W")
P = s.symbols("U0:10")
U = P[0]
V = s.symbols("V0:10")
J = s.symbols("h0:10")
j = s.I
cap = dict(zip("QCMN",[2,3,2,4]))
high = dict(zip("QCM",[2,3,4]))
labels = {name:s.Symbol(name) for name in names}
env = dict(labels)
env.update(k=1,ki=1,nu=n,ni=1/n,x=j*n*X,b11=-j*B,b02=labels["b20"]+E,
           pp=2+2*E-2*labels["b20"]-d,c21=-j*F,c30=C0+labels["c12"],I2=W/n)
for i in range(10):
    env[f"P{i}"]=(j*n)**(i+1)*P[i]
    env[f"T{i}"]=(j*n)**i*V[i]
norm = {l:(j*n)**(3 if l=="N" else 2) for l in cap}
q = s.Rational


def collect(tab):
    """Endpoint bounds, free leading forms and the two polarized changes."""
    fast_spin={}
    main={}
    pulse={}
    for label in cap:
        both,slow,rapid=[],[],[]
        amp={}
        for m,c in terms(tab[label]):
            k,_,y = degree(m)
            if label=="Q":
                xw = m.get("x",0)+sum(i for a,i in m.items() if a.startswith("P"))+2*y
                assert k+2*y<=4 and xw<=6
                if k+2*y==4 and xw==6:
                    both.append(s.Rational(str(c))*s.prod(labels[a]**i for a,i in m.items()))
            loss=cap[label]-k-y
            assert loss>=0
            top=label in high and y-loss==high[label]
            if label in high:
                assert y-loss<=high[label]
            extra=tuple(sum(m.get(a,0) for a in pair) for pair in
                        [osc[:2],osc[2:4],osc[4:6],osc[6:]])
            if any(extra):
                assert not top and loss>0
                assert sum(x!=0 for x in extra)==1
                kind=next(i for i,x in enumerate(extra) if x)
                at= (kind,extra[kind])
                assert at in [(0,1),(0,2),(1,1),(2,1),(3,1)]
                amp[at]=min(amp.get(at,100),loss)
            if loss and not top and not (any(extra) and loss<=2):
                continue
            term=s.Rational(str(c))*s.prod(env[a]**i for a,i in m.items())/norm[label]
            if top:
                assert y>=high[label]
                rapid.append(term*(-n*z)**(y-high[label]))
            if not loss:
                slow.append(term)
            if any(extra) and loss<=2:
                assert at in [(0,1),(1,1)]
                pulse[label,at[0],loss] = pulse.get((label,at[0],loss),0)+term
        if label=="Q":
            a0,b0,c0,h0,n0=[labels[a] for a in "x P0 T0 ki nu".split()]
            assert s.expand(3*sum(both)+(4*a0*b0+12*h0**2*n0*c0)*c0**2)==0
            print("3Q joint maximum",3*sum(both))
        for key,delay in amp.items():
            assert delay>={(0,1):1,(0,2):4,(1,1):2,(2,1):4,(3,1):4}[key]
        main[label]=s.expand(sum(slow))
        if label in high:
            fast_spin[label]=s.expand(sum(rapid))
        print(label,"minimum explicit H degrees (pair 0,1,2,3 and multiplicity)",amp)
    for (label,kind,index),poly in pulse.items():
        a,b = labels[osc[2*kind]],labels[osc[2*kind+1]]
        p = s.expand(poly.subs({b:j*a}))
        if index==1+kind:
            assert s.expand(p.subs(X,1))==0
        pulse[label,kind,index] = p.subs(a,j*n)
    return main,fast_spin,pulse


def logarithmic(poly,scale):
    hvars=(h,)+J[1:]
    rates=dict(zip(hvars,hvars[1:]))
    jet=s.Integer(1)
    mp={}
    for i,var in enumerate(V):
        if poly.has(var):
            mp[var]=scale*jet
        if not poly.has(*V[i+1:]):
            break
        jet=s.expand(h*jet+sum(w*jet.diff(t) for t,w in rates.items()))
    return s.expand(poly.subs(mp))


def solve_linear(f,v):
    pivot=f.diff(v)
    assert pivot and not pivot.free_symbols
    ans=s.expand(v-f/pivot)
    assert not ans.has(v)
    return ans


def high_edges(top):
    q0,c0,m0=[logarithmic(top[k],1) for k in "QCM"]
    dh=solve_linear(q0,J[1])
    du=solve_linear(m0.subs(J[1],dh),P[1])
    rel=s.expand(-2*c0.subs(J[1],dh))
    assert rel==13*X*h+5*X**2+10*z-1
    print("X h U z system",rel,"= 0, dh =",dh,"du =",du)
    xx=X**2
    # Both possible finite limits. In the first, X^2=1.
    r=s.symbols("r")
    mp={h:-4*X/13,U:r*X,z:0}
    dh0=s.expand(dh.subs(mp)).subs(xx,1)
    du0=s.expand(du.subs(mp)).subs(xx,1)
    rv=solve_linear(dh0,r)
    assert rv==-q(21,26) and du0.subs(r,rv)==q(3407,1352)
    print("z*=0, X U",rv,"remaining derivative",du0.subs(r,rv))
    mp={z:(1-xx)/2,U:X-2/(13*X),h:-4/(13*X)}
    dh1=s.expand(dh.subs(mp))
    du1=s.expand(du.subs(mp))
    assert dh1==q(2,13)-xx/4-16/(169*xx)
    assert s.expand(du1+6*dh1)==q(165,52)-21*xx/8
    print("z*!=0, h' =",dh1,"and U'+6h' =",s.expand(du1+6*dh1))


def clock_limits(raw):
    forms={}
    jets=J[1:]+P[1:]
    for name,f in raw.items():
        w=logarithmic(f,T)
        if name=="C":
            assert not w.subs(T,0)
            w=s.cancel(w/T)
        forms[name]=s.expand(w).subs(T**2,G)
        assert not forms[name].has(T)
        if name!="C":
            assert not forms[name].subs(G,0).has(h,*J[1:])
        if name in high:
            assert forms[name].as_poly(G).degree()==high[name]//2
    growth={h:U+J[0],**{t:t*U for t in jets}}
    for name,goal in [("C",q(9,4)),("M",3*(1+G)*(1+16*G))]:
        f=s.Poly(forms[name].subs(growth,simultaneous=True),U)
        assert f.degree()==2 and s.expand(f.LC()-goal)==0
        print(name,"U^2",s.factor(f.LC()))
    limit={X:1,U:1-R,h:-R,**dict.fromkeys(jets,0)}
    eq={k:v.subs(limit).expand() for k,v in forms.items()}
    e=solve_linear(eq["Q"],E)
    assert e==s.expand(B+q(1,2)-R+(1-4*R)*G)
    c=solve_linear(eq["M"].subs(E,e),C0)
    cr=s.factor(eq["C"].subs(E,e))
    nr=s.factor(eq["N"].subs({C0:c,E:e}))
    print("leading E =",e,"C0 =",c)
    print("C/T =",cr,"N =",nr)
    assert s.expand(cr-(R-1)*(9*R+2*G-4)/4)==0
    assert s.expand(nr.subs(G,0)+4*(R-1)**2*(2*R-1)/15)==0
    assert s.expand(nr.subs(G,2-9*R/2)+2*(R-1)**2*(3*R-2)*(16*R-7)/5)==0
    assert s.expand(c.subs(R,1)+F-(58*G**2+8*G+1)/6)==0
    # At the zero t-rate with R=1,g=0, keep the first changing spin slope.
    t,r=s.symbols("t r")
    mp={X:1,E:B-q(1,2),h:-1+t*(U+r),U:t*U,G:t*G,**dict.fromkeys(jets,0)}
    q0,c0=[s.expand(forms[k].subs(mp,simultaneous=True)) for k in "QC"]
    assert q0.coeff(t,0)==c0.coeff(t,0)==0
    assert q0.coeff(t,1)==-2*U+6*G
    assert (c0-9*q0/4).expand().coeff(t,1)==(-5*U+r)/4
    print("zero rate at zero spin",q0.coeff(t,1),s.expand(c0-9*q0/4).coeff(t,1))
    return e


def linear_tests(raw,pulse,e):
    # Use absolute (U,T) variation. If (D/(jn)) tends to S on the
    # perturbation, then normalized spin jets vary by this recurrence.
    base={X:1,U:1-R,E:e,**dict.fromkeys(P[1:],0)}
    du={p:S**i for i,p in enumerate(P)}
    dt={}
    for i,v in enumerate(V):
        base[v]=T*(-R)**i
        dt[v]=(S-R)**i
        du[v]=0 if i==0 else (S-R)*du[V[i-1]]+T*(-R)**(i-1)
    def val(f):
        return s.expand(f.subs(base))
    def vary(f,mapping):
        return sum(val(f.diff(v))*coef for v,coef in mapping.items()).expand()
    def pol(f):
        f=s.cancel(f)
        ans=s.cancel((f.subs(T**2,G)))
        if ans.has(T):
            return s.expand(f).subs(T**2,G)
        return ans
    matrix=[]
    for name in "QCM":
        f=raw[name]
        left,right=vary(f,du),vary(f,dt)
        direct=pulse.get((name,0,2),0)
        first=pulse.get((name,0,1),s.Integer(0))
        column=val(direct+2*T*first.diff(X)/(n*(2-R)))
        matrix.append([left,right,column])
    absolute=s.Matrix(matrix)
    zero=absolute.subs({G:0,T:0})
    assert zero[0,0]==2*S/3-2
    assert zero[0,1]==zero[2,1]==zero[1,0]==0
    for r,col,expect in [(q(1,2),-(2*S-1)**2/16,6),(1,-S*(S-1)/4,2)]:
        m=zero.subs(R,r)
        assert s.expand(m[1,1]-col)==0
        det=s.cancel(m[[0,2],[0,2]].det().subs(S,2*r-1))
        print("g=0, R",r,"diagonal",m[0,0],s.factor(m[1,1]),"augmented minor",det)
        assert det==expect
    # Convert to relative spin variation and C/T. No square root choice remains.
    arr=s.diag(1,1/T,1)*absolute*s.diag(1,T,1)
    mat=arr.applyfunc(pol)
    assert not any(v.has(T) for v in mat)
    for r,a,expected in [(q(2,3),-1,q(308,9)),(q(7,16),q(1,32),q(3848229,8388608)),
                         (1,G,3*G*(G+1)*(2*G-1))]:
        m=mat.subs({R:r,G:a})
        minors=[s.factor(m[[0,i],[0,1]].det()) for i in (1,2)]
        print("R",r,"g",a,"minors",*minors)
        if r==1:
            # A simultaneous root needs this resultant to vanish.
            res=s.factor(s.resultant(*minors,G))
            print("resultant",res)
            assert s.cancel(res/(S*(S-4)**2*(S-3)**5*(S-2)*(S-1)*(2*S-3)**2
                                  *(5*S-3)*(4*S*S-8*S+7)))==q(32,81)
            assert s.monic(s.gcd(*(f.subs(S,0) for f in minors)),G)==G
            assert s.cancel(minors[0].subs(G,-1)/((S-3)*(S-2)*(5*S-3)))==q(1,2)
            assert s.cancel(minors[0].subs(G,q(1,2))/((S-3)*(3*S**2-7*S+6)))==-q(1,2)
        else:
            assert s.monic(s.gcd(*minors),S)==S-3
        det=s.factor(m.subs(S,2*r-1).det())
        print("augmented",det)
        assert s.expand(det-expected)==0


if __name__=="__main__":
    try:
        rows, big, pulse = collect(reduced(raw(),width=4))
        high_edges(big)
        e = clock_limits(rows)
        linear_tests(rows,pulse,e)
        print("PASS. Bounded-speed equations, clock endpoint, indicial ranks and forcing.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
