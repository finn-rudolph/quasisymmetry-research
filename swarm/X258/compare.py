"""Cross-check ClockMixedJetEight's recurrence against unified.py's inputs.

Use the referee's decoder for the three source lists. Compare the output
with the writer's coefficients.make, which uses X152's formulas.
Run from the root with SW_MEM_GB=5 swarm/sw run X258 swarm/X258/compare.py.
"""
import sys
from functools import lru_cache

sys.path[:0] = ["swarm/X242/review", "swarm/X242"]
from direct import rows, S, g, D, W, E, F, R, C, ring, names, one, zero, part
from coefficients import make
from flint import fmpq as Q


def wt(i):
    if 5 <= i < 12:
        return i-4, 0, i-4
    if 12 <= i < 19:
        return i-12, 1, i-12
    if i in (19, 20, 21, 22, 24):
        m = {19:1, 20:1, 21:2, 22:2, 24:3}[i]
        return m-1, -m, int(i in (19, 21, 24))
    return {2:(1,0,0), 3:(-1,0,0), 4:(1,0,1), 35:(-1,0,0),
            36:(-1,0,0), 39:(1,-1,0)}.get(i, (0,0,0))


def codes(label):
    d, _, terms = rows[label]
    for coeff, key in terms:
        if 26 in key or 29 in key:
            continue
        n,t,j = (sum(wt(k)[i] for k in key) for i in range(3))
        n -= 2
        t += d
        assert n >= 0 and n%4 == t%2 == j%2 == 0
        yield coeff*(-1)**(j//2), ((40,)*(n//4) + (41,)*(t//2) +
                                    (42,)*((-t)//2) + key)


def derive(case):
    a0,b0,c0 = (1228,-172,-3) if case == 3 else (8497225,14984849,5666416)
    rel = a0*g*g+b0*g+c0

    def red(p):
        return (p % S**(m+1)) % rel

    def coeff(p):
        return part(red(p), "S", m)

    def inv(p):
        p = red(p)
        bar = part(p,"g",0) + (-g-Q(b0,a0))*part(p,"g",1)
        norm = red(bar*p)
        assert norm and norm.is_constant()
        q = bar/norm.to_dict()[(0,)*len(names)]
        assert red(p*q)==one
        return q

    m = 2
    ig = inv(g)
    a,b,d0 = (Q(-1,2),1,1-36*g) if case==3 else (Q(20,583),0,Q(5064,583))
    d = -12*g-d0
    pp = red(2*(g+1)*W-((2*g-1)*(g+1)*D/3+(5*g+1)*d/2+(53*g*g-17*g+2)/9))
    b02 = (d-pp)/2
    b20 = b02+Q(1,2)+3*g
    c30 = red(C+(58*g*g+8*g+1)/6)
    A = red(2*g*((2*g+1)*D-2*d-9*g-1))
    B = red(-g*((2*g-1)*d+6*g*g-4*g)/2)
    top = g*g-a*g
    nxt = -(4*g*g*(D-1)-2*a*g*D-2*b*g)
    x,P,y,z = 1+2*S,1+D*S,1+(2-D)*S,1+D*S
    I = zero

    def flow(p):
        return -S*p.derivative(0)

    def U():
        u = one
        for _ in range(6):
            u = 1+red((1-z)*u)
        assert red(u*z)==one
        return u

    def H():
        h = S*z
        body = g*(-F*ig*red((P-x)*h)**2 + g*y*y-a-b*(1-x*x+F*ig**2*red(h*h)**2)/2)
        return red(red(U()**2)*red(body))

    def ric():
        return red(-flow(x)-x*x+1-F*ig**2*red((S*z)**2)**2+2*y*S*z)

    def link():
        return red(flow(z)+P*z-z)

    def row(label):
        slot = {0:one,1:one,2:one,3:one,4:-x,25:b20,27:b02,28:c30,30:C,
                35:W,36:I,37:pp,39:red(S*z),40:F,41:g,42:ig}
        pj,yj = P-x,y
        for k in range(7):
            slot[5+k],slot[12+k] = pj,yj
            pj,yj = flow(pj),red(flow(yj)+P*yj)
        for k,i,u in [(1,19,A),(2,21,B),(3,24,2*g*B/3)]:
            v = red(u*red(z**k))
            slot[i] = red(v*(1-(E*S*S)**k))
            if k<3:
                slot[i+1] = red(v*(1+(E*S*S)**k))

        @lru_cache(None)
        def prod(key):
            return red(prod(key[:-1])*slot[key[-1]]) if key else one

        v = red(sum(c*prod(key) for c,key in codes(label) if key.count(39)<=m))
        prod.cache_clear()
        return v

    for m in range(2,7):
        x += S**m*(R if m==2 else -coeff(ric())/(m-2))
        P -= S**m*coeff(link())
        u = coeff(H())-E*nxt if m==3 else coeff(red(U()**2)*row("Q"))
        v = coeff(row("C"))
        r = -2*(g*g-a*g) if m==3 else m*2*g*(4*g+1)*(m-3)
        s = 2*g*g if m==3 else -4*g*g*(m-3)*(2*m-3)
        t = m*6*g*g*(16*g*m-74*g+7*m-23)
        w = -6*g*g*(16*g*m*m-98*g*m+108*g-m*m+m)
        det = red(r*w-s*t)
        dz,dy = red((s*v-w*u)*inv(det)),red((t*u-r*v)*inv(det))
        z += S**m*dz
        P += S**m*m*dz
        y += S**m*dy
        if m==2:
            I = coeff(row("M"))/48
            assert not row("M")
        assert not ric() and not link() and not row("C")
        assert not red(coeff(H())-E*nxt) if m==3 else not coeff(red(U()**2)*row("Q"))
        print(case, "step", m, "det", det, flush=True)

    u2 = red(U()**2)
    q = red(u2*row("Q"))/3
    mix = red(u2*row("M"))/12
    h = red(H()-top*E**2*S**4)
    return {k+str(j):part(v,"S",j) for k,v,js in
            [("Q",q,[3]),("M",mix,range(3,7)),("H",h,range(4,7))] for j in js}


for case in (3,1):
    values = derive(case)
    algebra, expected = make(case)
    assert values.keys()==expected.keys()
    for label,v in expected.items():
        assert all(not e or k in names for k,e in zip(algebra.names,v.degrees()))
        ref = ring.from_dict({tuple(p[algebra.idx[k]] if k in algebra.idx else 0
                                    for k in names):c for p,c in v.to_dict().items()})
        assert values[label]==ref, label
        print(case, label, len(ref), "terms identical", flush=True)
