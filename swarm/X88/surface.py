"""Hand-proof coefficient checks for the generic tangent plane of a position surface.

All inputs are normalized raw rows from raw.py. For the cylinder use R_j and
S_j and the ordinary derivation on t,c,d,y,w, rather than differentiating
frame-dependent Bishop coordinates.
"""
from fractions import Fraction
import sympy as sp

from raw import PROFILE, TorusRing, evaluate, face, raw_rows, row


def extract(ring, f, **powers):
    terms = []
    for mon, co in ring.terms(f):
        m = dict(mon)
        if all(m.pop(k, 0) == n for k, n in powers.items()):
            terms.append((tuple(m.items()), co))
    return ring.normal(evaluate(terms, ring.env, ring.one))


def quadratic_and_spin():
    ring = TorusRing(("y", "U", "V", "delta", *PROFILE))
    env = ring.env.copy()
    t, ti, c, ci, d, di, y, U, V, delta = ring.ring.gens()[:10]
    twist = delta*t+2*(c-d)
    env.update(a=c+d-(delta*t+y)/2, u=U*ci-twist, v=V*di+twist, r2=0*t, s2=0*t)
    # D^2(cd)=cd*(r2+s2+2uv). Both r2 and s2 have cancelled in the difference.
    remainder = ring.normal(t*evaluate(row("C3")[1],env,ring.one) - 16*c*d*env["u"]*env["v"])
    a, b, u, v = env["a"], env["a"]+delta*t, env["u"], env["v"]
    q, dq = c*d, d*U+c*V
    hF, omF = env["hF"], env["omF"]
    A, B = c*b+d*a, d*b+c*a
    low = (4*q*(ti-hF)-8*q*A-2*ti*(c*c+d*d)+17*ti*B/2-23*ti*A/2
           +(5*hF-env["hFF"])*ti+2*omF*ti*(A-B)
           -env["omG"]*ti*(hF*(a+b)+2*(b-a)*(d*a-c*b)))
    displayed = 16*(c+d)*dq-ti*(c*u+d*v)+4*q*(b*u+a*v)+(4-omF)*ti*a*b+low
    assert not ring.normal(remainder-displayed)
    pieces = {}
    for ex, co in remainder.terms():
        degree = sum(ex[6:9])
        assert degree <= 2
        if degree == 2:
            pieces[ex] = co
    assert ring.ring.from_dict(pieces) == -2*y*(d*U+c*V)+(4-env["omF"])*ti*y*y/4
    spin = ring.normal(c*remainder.derivative(7)-d*remainder.derivative(8))
    assert spin == -(c-d)*ti+4*delta*t*c*d
    dy = 2*(U+V-delta*t*y/2-env["hF"]+env["a"]**2+2*delta*t*c)
    assert c*dy.derivative(7)-d*dy.derivative(8) == 2*(c-d)
    print("full C3 grouping agrees coefficientwise")
    print("[degree 2](t*C3-8*D^2q) = -2*y*Dq + (4-omF)*y^2/(4*t)")
    print("spin derivative of remainder = -(c-d)/t+4*delta*t*c*d; spin derivative of Dy = 2*(c-d)")


def ray():
    t, c, q = sp.symbols("t c q", nonzero=True)
    h = sp.symbols("h:5")
    env = dict(t=t, ti=1/t, c=c, d=q/c, a=0)
    for head, speed, slope in (("r","u",h[0]), ("s","v",1-h[0])):
        p = sp.Integer(1)
        for j in range(1,5):
            dh = sum(p.diff(h[i])*h[i+1] for i in range(j-1))
            p = sp.expand(dh+(slope-(j-1))*p)
            env[speed if j==1 else head+str(j)] = p/q**j

    def leading(name):
        terms = [(m, sp.Rational(int(f.p),int(f.q))) for m, f in face(row(name)[1],"velocity")]
        return sp.factor(evaluate(terms,env,sp.Integer(1)))

    w, H = leading("L4_W11"), leading("L4_H03")
    assert sp.expand(w-32*(h[2]-h[1])/q**2) == 0
    H = sp.factor(H.subs({h[2]:h[1],h[3]:h[1]}))
    assert sp.expand(H+8*t**2*(h[0]-h[1])*(h[0]-h[1]-1)/(3*q**3)) == 0
    print("on y=0, Dq=1: W11/i =", w)
    print("H03 after h2=h3=h1 =", H)


def cylinder():
    swap = {"K0":"Kb0", "u0":"ub0", "g0":"gb0", **{f"Q{j}":f"Qb{j}" for j in range(4)}}
    swap.update({v:k for k,v in swap.items()})
    for name, sign in (("C3",1), ("L4_W11",-1)):
        original, exchanged = {}, {}
        for n, den, mon in raw_rows()[name]:
            co = Fraction(n,den)
            key = tuple(sorted((k,e) for k,e in mon))
            reflected = tuple(sorted((swap.get(k,k),e) for k,e in mon))
            original[key] = original.get(key,0) + co
            exchanged[reflected] = exchanged.get(reflected,0) + sign*co
        assert original == exchanged
    print("exchange of barred/unbarred inputs: C3 even, W11/i odd")
    cs = ("c1", "c2", "c3")
    ring = TorusRing(("y", "w", "delta", *cs, *PROFILE))
    names, env = ring.names, ring.env.copy()
    t, ti, c, ci, d, di, y, w, delta, c1, c2, c3 = ring.ring.gens()[:12]
    twist = delta*t+2*(c-d)
    a = c+d-(delta*t+y)/2
    env.update(a=a, u=ci*c1*y-twist, v=di*w+twist)
    dy = 2*(c1*y+w-delta*t*y/2-env["hF"]+a*a+2*delta*t*c)
    field = dict(t=t*y, ti=-ti*y, c=c1*y, ci=-ci**2*c1*y, d=w, di=-di**2*w,
                 y=dy, w=0*t, c1=c2*y, c2=c3*y)

    def D(f):
        assert not f.derivative(names.index("c3"))
        return ring.normal(sum((f.derivative(names.index(k))*val for k,val in field.items()), 0*t))

    def jets(through):
        for head, vel in (("r", "u"), ("s", "v")):
            r = env[vel]
            for j in range(2,through+1):
                r = ring.normal(D(r)+env[vel]*r)
                env[head+str(j)] = r

    def residual(name):
        return ring.normal(evaluate(row(name)[1], env, ring.one))

    jets(2)
    no_dw = residual("C3")
    field["w"] = ring.one
    jets(2)
    assert residual("C3") - no_dw == 8*c*ti
    field["w"] = ring.normal(-t*ci*no_dw/8)
    assert field["w"].degrees()[names.index("w")] == 1
    jets(3)
    assert not residual("C3")
    W = residual("L4_W11")
    assert W.degrees()[names.index("w")] == 2
    ww, wd2 = extract(ring,W,w=2), extract(ring,W,w=1,d=2)
    assert ww == 64*(c+2*c1)
    assert wd2 == -520*c-320*c1-128*ci*c1**2
    at_root = list(ring.ring.gens())
    at_root[names.index("c1")] = -c/2
    assert ring.normal(wd2.compose(*at_root)) == -392*c
    print("c=c(t): coefficient of Dw in C3 = 8c/t; solved Dw is affine in w")
    print("[w^2] W11/i =", ww)
    print("[w*d^2] W11/i =", wd2, "; at Ec=-c/2: -392*c")


if __name__ == "__main__":
    quadratic_and_spin()
    ray()
    cylinder()
