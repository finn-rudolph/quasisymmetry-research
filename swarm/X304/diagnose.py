"""Reproduce the 33405668 support mismatch and compare full rows with X153 H.

Run from the root with swarm/sw run X304 swarm/X304/diagnose.py.
This is a diagnostic over Q. The proof uses the Lean inputs and kernel.
"""
from pathlib import Path
import re
import sys

from flint import fmpq_mpoly_ctx

sys.path.insert(0, "swarm/X153")
from horizon import Horizon

# Original slot numbers through DL. z here is 1/G, i.e. 24 times slot 43.
# Keep separate variables for c,y,w,l until all polar jet substitutions finish.
names = ("k ki n ni X u p1 p2 p3 p4 p5 p6 v t1 t2 t3 t4 t5 t6 ma mb mc md me mf "
         "b20 b11 b02 c30 c21 c12 c03 j2 j4 jn I I4 pp pp2 spare a b s z L B DL "
         "c y w l").split()
ctx = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ctx.gens()))
zero = ctx.constant(0)
k, ki, n, ni, X, u, v, a, b, s, z, L, B, DL, c, y, w, l = (
    g[j] for j in "k ki n ni X u v a b s z L B DL c y w l".split())
b20, b11, b02, c30, c21, c12, c03, j2, I, pp = (
    g[j] for j in "b20 b11 b02 c30 c21 c12 c03 j2 I pp".split())


def read(file, name):
    """Read the actual packed Cartesian coefficients from Data/RowLift*.lean."""
    text = Path(f"lean-pressure/QS/Data/RowLift{file}.lean").read_text()
    result = zero
    for part in re.findall(r"def " + name + r"(?:_c\d+)? : CPoly :=\s*\[(.*?)\]", text, re.S):
        poly = {}
        for tag, num, code in re.findall(r"Int\.(negSucc|ofNat) \(nat_lit (\d+)\), nat_lit (\d+)", part):
            coeff = int(num) if tag == "ofNat" else -1 - int(num)
            poly[tuple(int(code).to_bytes(len(names), "little"))] = coeff
        result += ctx.from_dict(poly)
    assert result, name
    return result


def sub(f, **kw):
    return f.compose(*[kw.get(j, g[j]) for j in names])


def polar_rows():
    # ActiveClockFieldPolar, with the full corrections of ParticularAlgC
    # and ParticularAlgCubicQ. The jets for DL and B stay free until solved.
    rates = {j: read("Base", "rate_" + j) for j in ("k", "ki")}
    rates.update(X=read("Base", "rate_x"), u=a*u-b*v, v=a*v+b*u,
                 a=-2*a*a+L, b=s, s=-4*a*s+B, z=-2*a*z, L=DL)
    rates.update({"m"+j: read("Base", "rate_"+j) for j in "abcd"})

    def D(f):
        return sum((f.derivative(names.index(j))*q for j, q in rates.items()), zero)

    K, Ki, tilt = k*k, ki*ki, k*k*X*X*ni*ni
    cc = -36*K*X*c03 + 6*(K+3*Ki+3*tilt)*j2
    qc = 6*n*((12*Ki*u-6*K*X-12*ni*X*v)*c03 + (5*K-Ki+4*ni*v-tilt)*j2)
    Q = read("JetQ2", "jet_Q2_0")
    C = read("JetC", "jet_C_0") + cc
    M = (read("JetM", "jet_M_0") + qc + read("MultM", "mult_M_1")*cc
         + read("MultM", "mult_M_2")*D(cc))
    jets = dict(p1=rates["u"], t1=rates["v"], p2=D(rates["u"]), t2=D(rates["v"]),
                p3=D(D(rates["u"])), t3=D(D(rates["v"])))
    rL = -z*sub(sub(Q, **jets), L=zero)/8
    rDL = D(rL)
    rB = z*sub(sub(sub(sub(C, **jets), DL=rDL), B=zero), L=rL)/24
    rM = 32*K*z*sub(sub(sub(sub(M, **jets), DL=rDL), B=rB), L=rL)/24
    return rL-2*a*a, rB-4*a*s, rM


def lower(f):
    out = zero
    for mon, coeff in f.to_dict().items():
        if mon[5] >= 2 and mon[43]:
            out += ctx.from_dict({mon: coeff}) // (u*u*z) * (1-z*v*v)
        else:
            out += ctx.from_dict({mon: coeff})
    return out


def scale(f, degree):
    # LargeTiltRowsScale.piece after removing the common factor 24^9.
    for _ in range(5):
        f = lower(f)
    out = zero
    for mon, coeff in f.to_dict().items():
        m = list(mon)
        e = degree - sum(m[j] for j in (4, 5, 12, 40, 41)) - 2*m[42]
        power = (m[0]-m[1])//2
        j = m[43]
        pairs = max(0, min(power-j, e//2))
        pole = max(0, power-j-pairs)
        assert not (m[0]%2 or m[1]%2) and 2*pairs+pole <= e and pole <= j <= 4
        m[0] = m[1] = m[4] = m[43] = 0
        out += (ctx.from_dict({tuple(m): coeff}) * w**pole * c**(e-2*pairs-pole)
                * y**(j-pole) * (y*(u*u+v*v))**pairs * l**(j+pairs+pole-power))
    return out


def merge(p, q):
    """Cert.addP drops a zero sum only when matching codes are merged."""
    out = p.copy()
    for mon, coeff in q.items():
        if mon in out and out[mon]+coeff == 0:
            del out[mon]
        else:
            out[mon] = out.get(mon, 0) + coeff
    return out


def transform(p, fn):
    # Cert.sumAll pairs adjacent terms by packed order. The new slots for
    # l,w,c,y are 9,8,7,6, respectively, and the original jets are gone.
    order = [42, 41, 40] + list(range(38, 18, -1)) + [12, 50, 49, 47, 48, 5, 3, 2]
    ps = [fn(list(m), p[m]) for m in sorted(p, key=lambda m: tuple(m[i] for i in order))]
    while len(ps) > 1:
        ps = [merge(x, y0) for x, y0 in zip(ps[::2], ps[1::2])] + (ps[-1:] if len(ps)%2 else [])
    return ps[0]


def cancel(m, coeff):
    common = min(m[2], m[3])
    m[2] -= common
    m[3] -= common
    return {tuple(m): coeff}


def residual(p, extra, empty):
    # A product with const 0 retains a singleton. Multiplication by raw []
    # kills that term altogether, as required for a support comparison.
    terms = p.to_dict()
    for j in (19, 20, 21, 22):
        def replace(m, coeff):
            if m[j]:
                if empty:
                    return {}
                m[j], coeff = 0, 0
            return {tuple(m): coeff}
        terms = transform(terms, replace)
    return transform(merge(terms, extra.to_dict()), cancel)


def supported(m, spin):
    # Frame.normal and the explicit allowed products in LargeTiltRowsCheck.
    if m[49]:
        return False
    factors = sorted(j for j in (5, 12, 40, 41, 42, 47, 48, 50) for _ in range(m[j]))
    normal = len(factors)-m[48]-m[50]
    if (m[47] or m[50]) and normal >= (2 if spin else 3):
        return True
    basic = [[5], [12], [47], [48, 5], [48, 12], [48, 47], [50, 47]]
    slots = [[40], [41], [42]] + basic
    off = [[47], [48, 47], [50, 47]] + [[50, 48]+q for q in (basic if spin else slots)]
    return any(sorted(fst+snd+[50, 48]*j) == factors for fst in ([[]] if spin else slots)
               for snd in off for j in range(min(m[48], m[50])+1))


def main():
    source = Horizon().extend()
    d = 2-4*b20+2*b02-pp
    r = b20-b02
    h = (48*ni*j2+13*d*d+72*d*r-22*d+288*r*r-144*r-144*b11*b11-144*c30+144*c12+24)/16
    pi = (-12*r+2-d)*b11+4*(c21-c03)
    lam = 1+2*n*c*v*l+c*c*(n*n-(n*l)**2)
    t, tilt = l*y*(I*I*u+3*b11*v), n*b11*c*y

    def project(f):
        # X153 H uses m for ell, K for the pole and H for the free parameter.
        mapping = dict(g, d=d, K=ni*pi*w, Pi=pi, H=h, m=l, I2=I)
        out = zero
        for mon, coeff in f.to_dict().items():
            term = ctx.constant(coeff)
            for name, e in zip(source.names, mon):
                if e:
                    term *= mapping[name]**e
            out += term
        return ctx.from_dict(transform(out.to_dict(), cancel))

    assert project(source.combo) == h
    rows = polar_rows()
    cases = [
        ("radial", 8, 8*source.F["a"], 8*source.field["a"], -8*lam*a, 4*t+6*tilt),
        ("spin", 32, 32*source.F["s"], 32*source.field["s"], -64*lam*s, zero),
        ("pressure", 1, 16*source.Q, 16*source.R, zero, -360*t-108*tilt-d*y*(4*t+12*tilt)),
    ]
    for degree, (name, factor, full, face, rate, correction) in enumerate(cases, 2):
        p = factor*scale(rows[degree-2], degree)
        diff = ctx.from_dict(residual(p, rate, True))-project(full)
        assert not divmod(diff, l*y*(u*u+v*v)-c*c)[1], name
        extra = rate-project(face)+correction
        old = residual(p, extra, False)
        new = residual(p, extra, True)
        assert {m: co for m, co in old.items() if co} == new
        assert all(supported(m, name == "spin") for m in new)
        rejected = [m for m in old if not supported(m, name == "spin")]
        assert len(rejected) == (14 if name == "pressure" else 0)
        print(f"{name}: full difference modulo norm = 0, {len(new)} terms after correction, "
              f"{len(rejected)} unsupported zeros before fix")
        for m in rejected:
            print("  ", ctx.from_dict({m: 1}), "coefficient", old[m])


if __name__ == "__main__":
    main()
