"""Exact growing-speed transfer for X162. See projection.md.

All expressions are free real Cartesian rows. The first comparison uses
nonnegative weights of powers of the unknowns. The signed determinant
uses two endpoints of a cone of weights in (growth of k, growth of P).
"""
import traceback
from math import factorial
import sympy as s
from cartesian import raw,reduced,red,g,names,osc,zero,n,p

scale = dict(zip('QCMNB',[4,5,4,7,10]))
clock_off = {a:0 for a in osc}


def terms(f):
    for power,c in f.to_dict().items():
        yield {a:int(i) for a,i in zip(names,power) if i}, c


def degree(d,y='T',tilt=1):
    """Growth exponents of k, P, Y for p and x at most order P^1."""
    a = tilt*d.get("x",0)
    c = 0
    for name,i in d.items():
        if name.startswith("P"):
            a += i*(1+int(name[1:]))
        if name.startswith(y):
            a += i*int(name[1:])
            c += i
    return d.get("k",0)-d.get("ki",0),a,c


def bounds(tab):
    delta = {key:f-f.subs(clock_off) for key,f in tab.items()}
    assert 3*delta['Q'] == 2*(g['a']*p+g['b']*n)
    assert all(k<=0 and a<=1 and c<=1 for m,_ in terms(delta['C'])
               for k,a,c in [degree(m)])
    print('delta Q',delta['Q'])
    print('delta C',delta['C'])
    print('Uniform for all nonnegative growth exponents a,c: Q <= a, C <= a+c.')
    for name,cap in [('M',lambda a,c:3*a+c), ('N',lambda a,c:2+4*a+c)]:
        values = [degree(m) for m,_ in terms(delta[name])]
        corners = []
        for a,c in [(0,0),(0,1),(1,0),(1,1)]:
            v = max(r+i*a+j*c for r,i,j in values)
            assert v<=cap(a,c)
            corners.append(v)
        print(name,"forcing bounds at four corners",corners)
        top = 2 if name=='M' else 5
        for m,_ in terms(delta[name]):
            r,i,_ = degree(m,tilt=0)
            assert r+i <= top
            if r+i==top:
                assert any(s.startswith('T') and int(s[1:])>0 for s in m)
        print(name,"bounded x,Y, speed k. Top",top,"vanishes (positive jets of Y).")
        # At mixed linear growth z=1/(yk), x~P~1/z, Y~S/z.
        # Store 1/y in u and S in v. They are free, as all disk variables disappeared.
        total = zero
        assert all(not delta[name].derivative(a) for a in ['u','v'])
        for d,c in terms(delta[name]):
            r,i,j = degree(d)
            if r+i+j<scale[name]:
                continue
            assert r+i+j==scale[name] and r>=0
            term = c*g['u']**r
            for a,pow0 in d.items():
                if a in ['k','ki','x']:
                    continue
                if a[0] in 'PT':
                    term *= (factorial(int(a[1:]))*(2 if a[0]=='P' else g['v']))**pow0
                else:
                    term *= g[a]**pow0
            total += term
        total=red(total)
        print(name,"mixed growth, u=1/y and v=S:",total)
        test = g['a']*g['v']*g['ni']
        assert total == (9*test/2 if name=="M" else -3*test*g['u']**2/5)
    for key,f in tab.items():
        cubic = f - f.subs({a:0 for a in osc[4:]})
        if not cubic:
            print(key,"no cubic")
            continue
        gap = scale[key]-max(sum(degree(d)) for d,_ in terms(cubic))
        print(key,"cubic delay",gap)
        assert gap>3 and (key!="N" or gap>5)


def signed(tab):
    # Store j in u, switch T_i to the small jets of q=p-jY.
    j = g['u']
    mp = [j*(g[label]-g['P'+label[1:]]) if label[0]=='T' else g[label] for label in names]
    a,G,d = s.symbols("a G d")
    env = {label:s.Symbol(label) for label in names}
    env.update(x=a,u=s.I,k=1,ki=1,ni=1/env["nu"],pp=2-4*env["b20"]+2*env["b02"]-d)
    P,Z = a+1,G/(2*(a+1))
    for i in range(10):
        env[f'P{i}'],env[f'T{i}'] = P,Z
        P,Z = P*(i+1)*a, Z*(2+(i-1)*a)
    eq = []
    for name,cap in zip("QCB",[2,3,8]):
        f = tab[name].compose(*mp) % (j*j+1)
        values = []
        for powers,c in terms(f):
            kdeg,r,h = degree(powers)
            # k^kdeg P^r q^h gives k^(kdeg+2h) (k^a)^(r-h).
            assert r-h<=cap and kdeg+r+h<=2+cap
            if r-h==cap and kdeg+r+h==2+cap:
                assert all(t not in powers for t in osc)
                values.append(s.Rational(str(c))*s.prod(env[l]**i for l,i in powers.items()))
        w = s.cancel(sum(values))
        assert not s.denom(w).has(G,d) and s.Poly(w,G,d).total_degree()<=1
        eq.append(w)
        print(name,"steep terms",len(values),"row",s.factor(w))
    det = s.factor(s.linear_eq_to_matrix(eq,[G,d])[0].row_join(s.Matrix([v.subs({G:0,d:0}) for v in eq])).det())
    print("steep determinant using G,d,1",det)
    expected = 6*s.I*a**7*(a+1)*(3*a+2)*(5*a+2)*(7*a+4)*(11*a*a+28*a+8)/(5*env['nu']**2)
    assert s.cancel(det/expected)==1


def indicial(tab):
    """Linearize the normalized free jets at each bounded-spin state."""
    S,dx,dv,du=s.symbols("S dx dv du")
    y2,tilt=s.symbols("y2 tilt")
    leading={label:s.Symbol(label) for label in names if label not in osc}
    leading.update(x=tilt,ni=1/leading["nu"])
    change={"x":dx}
    for sym,u,w in [("P",tilt+1,dx+dv),("T",0,du)]:
        for i in range(10):
            leading[sym+str(i)]=u
            change[sym+str(i)]=w
            u,w=(i+1)*u,(i+1)*dv*u+(i+1-S)*w
    equations=[(1-S-2*tilt)*dx+tilt*dv]
    constants=[]
    for label in "QC":
        row=const=0
        for m,c in terms(tab[label]):
            bound=sum(degree(m))
            assert bound<=scale[label]
            if bound<scale[label]:
                continue
            diff=m.get("k",0)-m.get("ki",0)
            assert diff%2==0
            part=s.Rational(str(c))*y2**(-diff//2)
            inc=0
            for a,i in m.items():
                if a in ["k","ki"]:
                    continue
                assert a in leading,a
                for _ in range(i):
                    part,inc=part*leading[a],inc*leading[a]+part*change.get(a,0)
            row+=inc
            const+=part
        equations.append(s.expand(row))
        constants.append(s.expand(const))
    matrix=s.linear_eq_to_matrix(equations,[dx,dv,du])[0]
    expected=[
        (0,-s.Rational(1,4),(S-1)**3*(S-2)*(S-3)*(S-4)),
        (1,-s.Rational(1,9),(S-5)*(S+2)*(8*S**2-59*S+65)*(8*S**2-11*S-40)),
        (1,s.Rational(5,583),(S+2)*(S+3)*(40*S**2-1243*S+5529)*(40*S**2-683*S-200))]
    for x0,y,spec in expected:
        mp={tilt:x0,y2:y}
        if x0:
            mp[leading["pp"]]=2-4*leading["b20"]+2*leading["b02"]-8-80*y
        assert not any(s.expand(f.subs(mp)) for f in constants)
        val=s.factor(matrix.subs(mp).det())
        assert val and s.cancel(val/spec).is_Rational
        roots=s.ground_roots(val,S)
        assert all(z.is_Integer for z in roots)
        print("RQC at",y,"det",val,"all rational roots",sorted(roots))


if __name__=="__main__":
    try:
        tab = reduced(raw())
        bounds(tab)
        signed(tab)
        indicial(tab)
        print("PASS. All bounded-forcing transfers and the steep determinant.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

