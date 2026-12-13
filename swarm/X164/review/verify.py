"""Independent P5 check for X164. From X162's free Cartesian equations.
Use Dk/(omega*k)=s, decompose over Q(k), solve the profiles including pp2.
No imports from the lane scripts, X152, X151, X158, M23 or the strategy code.
"""
import traceback
import sympy as sp
from flint import fmpq_mpoly_ctx
from period import verify_roots
from swarm.X162 import cartesian

A,r,o=sp.symbols('A r o')

def collect(rows,a,forced):
    names="s k h A o u r U V j2 b20 b11 b02 c30 c21 c12 I4 e40 e31 e22 e13 e04 pp pp2".split()
    ring=fmpq_mpoly_ctx.get(names)
    g=dict(zip(names,ring.gens()))
    s,k,h,z,w,u,t,U,V=ring.gens()[:9]
    zero=ring.constant(0)
    def red(f):
        return ((f%(s*s+1+h**4-2*z*h*h))%(k*h-1))%(w*u-1)
    def D(f):
        return red(w*(k*s*f.derivative('k')-h*s*f.derivative('h')
                      +2*h*h*(h*h-z)*f.derivative('s')))
    n=a*w
    vals={key:g[key] for key in cartesian.profiles if key!="I2"}
    vals.update(k=k,ki=h,nu=n,ni=u/a,x=-n*s,P0=(w-n)*s,T0=(n-w)*(h*h-z),I2=w*(t+(a-1)*z))
    if forced:
        assert a==1
        vals.update(c=U*(k*k-z)+V*k*k*s,d=V*(k*k-z)-U*k*k*s)
        assert D(vals['c'])==-2*n*vals['d'] and D(vals['d'])==2*n*vals['c']
    else:
        vals['j2']=g['j2']
    assert D(vals['x'])==red(vals['x']**2+n*n*(1-h**4)+2*n*h*h*vals['T0'])
    for name in ['P','T']:
        for i in range(12):
            vals[name+str(i+1)]=D(vals[name+str(i)])
    # Restrict to c03=0; the other transported degrees vanish in all three cases.
    skip=set(cartesian.osc+['c03','j2'])
    inputs=[vals.get(key,zero) for key in cartesian.names]
    out={}
    for tag,pol in rows.items():
        assert all(e<=0 or key in vals or key in skip for key,e in zip(cartesian.names,pol.degrees()))
        v=red(pol.compose(*inputs,ctx=ring))
        grouped={}
        for m,coef in v.to_dict().items():
            assert m[0] in [0,1] and not m[1]*m[2]
            key=(tag,int(m[1]-m[2]),int(m[0]))
            grouped.setdefault(key,{})[(0,0,0)+m[3:]]=coef
        for key,d in grouped.items():
            out[key]=sp.sympify(str(ring.from_dict(d)).replace('^','**'),
                    locals={key:sp.Symbol(key) for key in names}|{'u':1/o})
    print('independent coefficients',a,forced,len(out))
    return out

def profile(rows,a,forced):
    E=collect(rows,a,forced)
    # Eliminate by an invertible Laurent monomial. Choose a short available row.
    pars={A,r,o}
    def unit(f):
        if not f or f.free_symbols-{A,o}: return False
        f=sp.factor(f)
        return f.as_coeff_Mul()[1]==A**f.as_powers_dict()[A]*o**f.as_powers_dict()[o]
    def solve(var,keys):
        nonlocal E
        v=sp.Symbol(var)
        opts=[]
        for key in keys:
            if key in E and E[key].has(v):
                f=E[key]
                if unit(f.diff(v)): opts.append((len(f.args),key))
        assert opts, (var, list(E))
        _,key=min(opts)
        f=E[key]
        value=sp.cancel(-f.xreplace({v:0})/f.diff(v))
        E={k:(sp.expand(q.xreplace({v:value})) if q.has(v) else q) for k,q in E.items()}
        assert not E[key],(key,E[key])
        E={k:q for k,q in E.items() if q}
        return value
    solved={}
    lower=[k for k in E if int(k[0][1])<4]
    def use(var,*keys):
        sol=solve(var,keys if keys else lower)
        for h in list(solved):
            solved[h]=sp.expand(solved[h].subs(sp.Symbol(var),sol))
        solved[var]=sol
    use('b11')
    use('b02',('Q2',2,0))
    use('b20',('Q3' if a==1 else 'Q2',-2,0))
    use('pp',('Q2',0,0))
    if forced:
        # The j2 degree of freedom becomes the two quadratures at zero shear.
        use("U")
        use("V",("C32",2,0))
    else:
        use('j2',('C32',2,0))
    use('c21')
    use('c12',('Q3',2,0))
    use('I4',('C32',0,0))
    use('c30',('Q3',0 if a==1 else -2,0))
    assert (set(lower)&E.keys())==(set() if a==1 else {('Q3',0,0)})
    for name,k in [('e13',('C43',0,0)),('e31',('C42',2,1)),('e04',('C43',2,1)),
                   ('e22',('C42',2,0)),('e40',('Q4',2,0))]:
        use(name,k)
    use('pp2',('Q4',0,0))
    pp2,pressure=solved["pp2"],solved["pp"]
    if forced:
        amp=solved["V"]
        assert not solved["U"] and not sp.cancel(amp-o*(1-2*A*r**2*o**2)/4)
        demo={A:2,r:sp.Rational(1,6),o:sp.sqrt(8)}
        assert not pressure.subs(demo) and amp.subs(demo)==demo[o]/36
        print("P4 demo",amp.subs(demo))
    assert all(f.free_symbols<=pars for f in list(E.values())+list(solved.values()))
    print('pressure',sp.factor(pressure),'remaining',list(E))
    if a==1:
        F=sp.cancel(E['Q4',-4,0]*5*A/(2*o**4*r**2))
        D=sp.cancel(E['C42',0,0]*15*A/o)
        assert F.is_polynomial(A,o,r) and D.is_polynomial(A,o,r)
        assert not sp.cancel(E['Q4',-2,0]-o**2*(2*A*r**2*o**2-5)*F/(10*A))
        assert len(E)==3
        assert not sp.expand(pressure-o**2*((A**2-1)*o**2*r**2+2*r-A/2))
        return F,D,pp2
    assert not sp.expand(pressure-2*o**2*(4*(1+r**2)*(A**2-1)*o**2-A+2*r))
    assert len(E)==3
    return list(E.values()),pressure

def substitute(f,a):
    # o nonzero, substitute for its square after stripping parity
    x=(A-4*r)/(2*(A*A-1)*r**2) if a==1 else (A-2*r)/(4*(A*A-1)*(1+r*r))
    f=sp.cancel(f).as_numer_denom()
    def polynomial(p):
        p=sp.Poly(p,o)
        b=p.degree()%2
        assert all(i%2==b for (i,) in p.monoms())
        return sum(v*x**(i//2) for (i,),v in p.terms())
    v=sp.cancel(polynomial(f[0])/polynomial(f[1]))
    p,q=v.as_numer_denom()
    assert all(y in (A,A+1,A-1,r if a==1 else r*r+1) for y,i in sp.factor_list(q)[1])
    return p

def projection(eqs,a):
    z=sp.Symbol('z')
    nz=A*(A*A-1)*(r if a==1 else 1+r*r)
    gb=sp.groebner([substitute(f,a) for f in eqs]+[z*nz-1],z,r,A,domain=sp.QQ)
    if a==2:
        assert list(gb)==[1]
        print('half speed pp=0 unit ideal')
        return
    assert len(gb)==3 and gb[0].diff(z)==1 and gb[1].diff(r)==1
    H=sp.Poly(gb[-1],A,domain=sp.QQ).clear_denoms(convert=True)[1].primitive()[1]
    ratio=sp.Poly(r-gb[1],A,domain=sp.QQ)
    assert H.degree()==14 and H.is_sqf and H.eval(1)
    print('saturated projection',H.as_expr())
    return H,ratio

def run():
    raw=cartesian.raw(4,plateau=False)
    f0,d0,p0=profile(raw,1,False)
    f2,_=profile(raw,2,False)
    f1,d1,p1=profile(cartesian.raw(4,plateau=True),1,True)
    assert f0==f1 and not sp.expand(d1-d0-12*A**2*(2*A*o**2*r**2-1)*(3*A*o**2*r**2-1))
    print('F',f0,'D shift',sp.factor(d1-d0))
    projection(f2,2)
    for j,(d,p) in enumerate(((d0,p0),(d1,p1))):
        H,ratio=projection([f0,d],1)
        assert H.gcd(sp.Poly(substitute(p,1).subs(r,ratio.as_expr()),A)).degree()==0
        print('pp2 nonzero on every lift')
        verify_roots(H,ratio,p,j)
    print("PASS")

if __name__=='__main__':
    try:
        run()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
