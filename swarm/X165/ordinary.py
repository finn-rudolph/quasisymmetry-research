"""X165. Steep residual and mixed determinant with no first pair.

Adapts X162 four.steep and faces.indicial with the same normalizations,
retaining the full slope and the mixed spin, respectively.
"""
import traceback
import sys
sys.path.insert(0,"swarm/X162")
import sympy as s
from cartesian import raw,reduced,g,names,osc
from faces import terms,degree


def steep(tab):
    # Both vertices of the signed weight cone, including powers of y.
    a,G,d,y = s.symbols("slope G d0 y")
    j=g["u"]
    mp=[j*(g[t]-g["P"+t[1:]]) if t.startswith("T") else g[t] for t in names]
    env={t:s.Symbol(t) for t in names}
    env.update(x=a*y,u=s.I,k=1,ki=1,ni=1/env["nu"],pp=2-4*env["b20"]+2*env["b02"]-d)
    P,Z=(a+1)*y,G/(2*(a+1)*y)
    for i in range(13):
        env[f"P{i}"],env[f"T{i}"]=P,Z
        P,Z=P*(i+1)*a*y,Z*(2+(i-1)*a)*y
    eq=[]
    for name,cap in zip("QCN",(2,3,5)):
        f=tab[name].compose(*mp)%(j*j+1)
        expr=0
        for powers,c in terms(f):
            k,r,h=degree(powers)
            assert r-h<=cap and k+r+h<=2+cap
            if r-h==cap and k+r+h==2+cap:
                expr+=s.Rational(str(c))*s.prod(env[z]**i for z,i in powers.items())
        v=s.cancel(expr/y**cap)
        assert not v.has(y)
        eq.append(v)
    dval=4+4*G+4*(1+4*G)/a
    assert not s.cancel(eq[0]-a*a*(d-dval)/3)
    c=s.cancel(eq[1].subs(d,dval))
    f=4*a*a-a-2
    gval=(5*a*a+16*a+8)/(16*f)
    assert not s.cancel(c+4*s.I*(a+1)*f*(gval-G))
    print("steep d0",dval,"G",gval)
    # Keep all oscillators free through the top N comparison.
    moving=s.factor(eq[2]-eq[2].subs({env[t]:0 for t in osc}))
    expected=-s.I*a*a*(a-2)*(a+1)*(a+2)*env["a"]/(5*env["nu"])
    assert not s.cancel(moving-expected)
    print("N oscillator term",moving)
    residual=s.factor(eq[2].subs(env['a'],0).subs(d,dval).subs(G,gval))
    print('residual',residual)
    assert not any(t>1 for t in s.ground_roots(residual.as_numer_denom()[0],a))
    assert residual.free_symbols=={a} and not s.ground_roots(residual.as_numer_denom()[1],a)
    for k in 'QCMN':
        only={a:0 for a in ['a','b']+osc[4:]}
        delta=tab[k].subs(only)-tab[k].subs(dict.fromkeys(osc,0))
        print('second change',k,'pieces',len(delta.to_dict()),'max',max((sum(degree(m)) for m,c in terms(delta)),default=-99))
        if k in 'MC':print(delta)
def indicial(tab):
    """Linearize the normalized free jets at the mixed state."""
    S,dx,dv,du=s.symbols("S dx dv du")
    spin=s.symbols("w")
    y2,tilt=s.symbols("y2 tilt")
    leading={label:s.Symbol(label) for label in names if label not in osc}
    leading.update(x=tilt,ni=1/leading["nu"])
    change={"x":dx}
    for sym,u,w in [("P",tilt+1,dx+dv),("T",spin,du)]:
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
    yy=-s.Rational(3711,57904)
    ww=29/(16*yy)-4
    mp={tilt:1,y2:yy,spin:s.sqrt(ww),leading["pp"]:2-4*leading["b20"]+2*leading["b02"]-8-20*s.Rational(29,16)}
    print("S2",ww)
    assert not any(s.expand(f.subs(mp)) for f in constants)
    det=s.factor(matrix.subs(mp).det())
    print("mixed",det,s.ground_roots(det,S))
    assert det and det.free_symbols=={S} and not any(t>0 for t in s.ground_roots(det,S))
if __name__=='__main__':
    try:
        from faces import scale
        tab=reduced(raw(),width=4)
        steep(tab)
        indicial(tab)
        print("PASS")
    except Exception:traceback.print_exc();raise SystemExit(3)
