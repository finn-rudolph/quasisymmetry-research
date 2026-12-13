"""Exact arclength and conic checks. See axis.md for the reductions.
SW_THREADS=1 swarm/sw run X152 swarm/X152/check.py [--compare]
"""
import sys
from math import factorial
from flint import fmpq, fmpq_mpoly_ctx, Ordering
from meridian import Meridian

COMPARE = "--compare" in sys.argv


def build(extra, configure, order):
    """Generate the rows and optionally compare every coefficient with Q5."""
    r = Meridian(extra)
    configure(r)
    rows = r.compute(order)
    if COMPARE:
        from rounds.R22.strategy.review.rows import Disk
        s = Disk(extra)
        configure(s)
        assert s.names == r.names
        other = s.compute(order)
        assert other.keys() == rows.keys()
        for k, p in rows.items():
            assert p == other[k], (k, "terminal mismatch")
        for m in range(1, order+1):
            for x, y in zip(r.X[m], s.X[m]):
                assert x == y.subs({"x": 1}), (m, "shape mismatch")
    return r, rows


def free_jets(top, depth=9):
    def init(r):
        S, P, T, n, L, k, I = r.get("S P T n L k I2")
        r.sigma, r.tau = S, I+T
        r.d.update(k=k*P, L=-L*P, S=-n*(1+S*S+L**4)-2*T*L**2)
        for s in "PT":
            for j in range(depth):
                r.d[s+str(j) if j else s] = r.g[s+str(j+1)]
            r.block.append(s+str(depth))
        x, y = r.x, r.y
        for j, m, a, b in [(1, 1, "a", "b"), (2, 2, "c", "d"),
                           (3, 1, "a3", "b3"), (3, 3, "c3", "d3")]:
            ca, si = pair_power(x, y, m, r.one, r.z)
            r.osc[j] = (r.osc.get(j, r.z) + r.q**((j-m)//2) *
                        (ca*r.g[a]+si*r.g[b]))
            r.d[a], r.d[b] = -n*m*r.g[b], n*m*r.g[a]
        r.p.update(j2=0, j4=0, c03=0)
    extra = "S P T a b c d a3 b3 c3 d3 " + " ".join(
        v+str(i) for i in range(1, depth+1) for v in "PT")
    return build(extra, init, top)


def generic():
    r, f = free_jets(4)
    n, k, s, p, dp, t, i, a, b = r.get("n k S P P1 T I2 a b")
    q = f["Q2"]
    assert q-r.sub(q, a=r.z, b=r.z) == 2*((p-n*s)*a+n*b)/3
    assert q.degrees()[0] == 3 and r.coeff(q, S=3) == 32*p*n**3/3
    assert q.degrees()[r.idx["k"]] <= 2
    assert f["C32"] - r.sub(f["C32"], c=r.z, d=r.z) == -r.g["d"]/2
    # Simple tilt pole with regular curvature and torsion.
    for label, power, mult, lead in [
        ("Q3", 7, -32*k**2*n**5, -4*n**5*(14*t-13*i+51*n*r.L**2)),
        ("Q4", 11, 9856*k**4*n**7/5, n**7*(10584*k**2*t-9828*k**2*i+3996*n)/5),
    ]:
        v = f[label]
        assert v.degrees()[0] == power
        assert r.coeff(v, S=power) == p*mult
        assert not r.red(r.coeff(v, S=power-1, P=0)+mult*dp*r.h-lead)
    print("Regular tilt pole excluded by Q2, Q3, Q4 with all oscillators.")
    simple_zero(r, f)
    multiple_zero(r, q)


def simple_zero(r, rows):
    # At z=k^2 with simple zero let a=nu*res(sigma), b=res(T), c=nu/z'.
    # Normalize n=1 after checking homogeneity below. d=1/c.
    R = fmpq_mpoly_ctx.get(("a", "b", "c", "d"))
    a, b, c, d = R.gens()
    one = R.constant(1)
    sub = dict(S=a, T=b, P=one/2, n=one, h=one)
    weight = dict(S=2, T=2, P=2, L=1, k=-1)
    for j in range(1, 10):
        factor = (-1)**j*factorial(j)
        sub["P"+str(j)] = factor*one/2
        sub["T"+str(j)] = factor*b
        for s in "PT":
            weight[s+str(j)] = 2*j+2
    for label, top, scale, expected in [
        ("Q2", 8, 0, -(11*a+2*b*c-16)/6),
        ("C32", 10, 0, 9*(29*a-44)/2),
        ("Q3", 14, -1, 8711*a-1092*c**2-13316),
    ]:
        total = R.constant(0)
        for m, v in rows[label].to_dict().items():
            w = sum(weight.get(s, 0)*int(y) for s, y in zip(r.names, m))
            assert w <= top
            if w < top:
                continue
            term, power = one*v, 0
            for s, y in zip(r.names, m):
                if not y:
                    continue
                j = int(y)
                if s in ("k", "L"):
                    assert not j % 2
                    term *= (c if s == "L" else d)**(j//2)
                    power += (j if s == "k" else -j)//2
                else:
                    power += {"n": 1, "S": -1, "h": -1}.get(s, 0)*j
                    term *= sub[s]**j
            assert power == scale, (label, power)
            total += term
        total = (total % (a*a-a+c*c+2*b*c)) % (c*d-1)
        lead, rem = divmod((total*c**5) % (c*d-1), 4*b*b+1)
        assert not rem
        if label == "Q2":
            assert lead == c**5*expected
        else:
            reduced = (lead.compose(a, (16-11*a)*d/2, c, d)*c**10) % (c*d-1)
            assert reduced % (a*a-12*a+c*c+16) == c**14*expected
    assert 8711*fmpq(44, 29)-1092*(-fmpq(44, 29)**2+12*fmpq(44, 29)-16)-13316
    print("Simple z zero forces 4 res(T)^2+1=0.")


def multiple_zero(r, q):
    # Weight of z^(-1) is 2 and a differentiation costs strictly less than 2.
    # Keep T ~ t1/z and sigma ~ u/z. Leading Q2 times z^4.
    weights = {"L": 1, "k": -1, "S": 2, "T": 2, "P": 2}
    derivative = ["P"]
    for j in range(1, 10):
        for v in "PT":
            weights[v+str(j)] = 2+2*j
            derivative.append(v+str(j))
    lead = r.z
    for m, c in q.to_dict().items():
        w = sum(weights.get(s, 0)*int(j) for j, s in zip(m, r.names))
        assert w <= 8
        if w == 8 and not any(m[r.idx[s]] for s in derivative):
            lead += r.R.from_dict({m: c})
    S, T, n = r.get("S T n")
    lead = r.sub(lead, k=r.one, L=r.one)
    assert not (3*lead + 4*n*T**3) % (n*S**2+n+2*T)
    print("Repeated z zero with affine inverse torsion forces t1=0.")


def pair_power(x, y, m, one, zero):
    a, b = one, zero
    for _ in range(m):
        a, b = x*a-y*b, x*b+y*a
    return a, b


def harmonic(r, m, pair, count, sign):
    c, s = pair_power(r.x, r.y, m, r.one, r.z)
    u, v = r.get(pair)
    h, t = pair_power(r.K, -sign*r.Y, count, r.one, r.z)
    return r.red((u*h-v*t)*c + (u*t+v*h)*s)


def conic(ratio, top, modes=(), tilt=0, free_D=False):
    """R=omega/n or a rational. tilt=1,2 for additions C/k,C/k^2."""
    def init(r):
        S, A, n, k, L, I = r.get("S A n k L I2")
        D = r.g["D"] if free_D else r.one
        C = r.g["C"] if tilt else r.z
        R = r.g["R"] if ratio is None else ratio*r.one
        o = R*n
        r.sigma = S + C*L**tilt
        r.tau = I+(o-n)*A+((n-2*o)*D-n)*L**2/2
        if tilt:
            r.tau -= n*C**2*L**(2*tilt-2)/2
        r.d.update(k=o*k*S, L=-o*L*S, S=-o*(1+S**2-D*L**4))
        r.rules[:0] = [S**2+1+D*L**4-2*A*L**2, r.g["Z"]*A-1]
        r.K, r.Y = k**2-A, k**2*S
        assert not r.red(r.D(r.K)-2*o*r.Y)
        assert not r.red(r.D(r.Y)+2*o*r.K)
        for degree, m, pair in modes:
            freq = fmpq(m, 2)/ratio
            assert freq.q == 1 and freq
            osc = harmonic(r, m, pair, int(abs(freq)), 1 if freq > 0 else -1)
            r.osc[degree] = r.osc.get(degree, r.z) + r.q**((degree-m)//2)*osc
        r.p.update(j2=0, j4=0, c03=0)
    extra = "S Z A D C R U1 V1 U V U3 V3 Ua Va U2 V2 U4 V4"
    r, f = build(extra, init, top)
    return r, coefficients(r, f)


def coefficients(r, rows):
    """Laurent k^d S^i coefficient rows, S=k'/(omega*k)."""
    ans = {}
    j, h, s = (r.idx[v] for v in ("k", "L", "S"))
    for label, p in rows.items():
        assert p == r.red(p)
        d = {}
        for m, c in p.to_dict().items():
            assert m[s] <= 1 and m[j]*m[h] == 0
            key = label, int(m[j]-m[h]), int(m[s])
            a = list(m)
            a[j] = a[h] = a[s] = 0
            d.setdefault(key, {})[tuple(a)] = c
        for key, b in sorted(d.items()):
            ans[key] = r.R.from_dict(b)
    return ans


def tilt():
    r, f = conic(2, 2, tilt=1, free_D=True)
    D, C, n = r.get("D C n")
    assert f["Q2", -5, 1] == -4*C*n**4*(45*D**2-184*D+7)/3
    assert all(45*d**2-184*d+7 for d in [1, fmpq(1, 9)])
    r, f = conic(None, 2, free_D=True)
    R, D, A, n = r.get("R D A n")
    test = f["Q2", -6, 0] - 16*A*n**4*R*(R-1)*(D-1)/3
    assert not test % (D*(2*R-1)**2-1)
    print("Conic Riccati alternatives reduced to D=1 and sigma=S.")


def subset(c, degree):
    return {k: q for k, q in c.items() if int(k[0][1]) == degree}


def sub(r, c, p):
    return {k: v for k, q in c.items() if (v := r.sub(q, **p))}


def combine(r, u, v):
    # Retain zero-valued assigned variables.
    return {k: r.sub(x, **v) for k, x in u.items()} | v


def solve(r, c, keys, unknowns):
    """Exact triangular solve. Every pivot must be a unit in Q[A^+-1,n^+-1]."""
    rows = [c[k] for k in keys]
    sol = {}
    for v in unknowns.split():
        row = next(q for q in rows if len(r.diff(q, v)) == 1)
        rows.remove(row)
        pivot = r.diff(row, v)
        ((m, a),) = pivot.to_dict().items()
        deg = dict(zip(r.names, m))
        inv = (r.g["Z"]**deg["A"] * r.g["A"]**deg["Z"] *
               r.h**deg["n"] * r.n**deg["h"] / a)
        assert r.red(pivot*inv) == 1
        value = r.red((r.g[v]*pivot-row)*inv)
        assert not r.diff(value, v)
        sol = combine(r, sol, {v: value})
        rows = [r.sub(f, **{v: value}) for f in rows]
    assert not rows and not sub(r, {k: c[k] for k in keys}, sol)
    return sol


def remove_R1(r, c, key):
    if r.diff(c[key], "R"):
        c[key], rem = divmod(c[key], r.g["R"]-1)
        assert not rem


def lower(r, c):
    """R != 1. Selections leave two even scalar compatibilities at degree 3."""
    c2 = subset(c, 2)
    remove_R1(r, c2, ("Q2", -2, 0))
    p = solve(r, c2, [("Q2", i, j) for i, j in [(2, 0), (2, 1), (-2, 0), (0, 0)]],
              "b20 b11 b02 pp")
    left = sub(r, c2, p)
    if left:
        p = combine(r, p, solve(r, left, [("Q2", 0, 1)], "U1"))
        assert not p["U1"]
    assert not sub(r, c2, p)
    c3 = sub(r, subset(c, 3), p)
    remove_R1(r, c3, ("Q3", -2, 0))
    keys = [("Q3", 2, 0), ("Q3", -2, 0), ("Q3", 2, 1), ("C32", 0, 0)]
    opts = "c30 c12 c21 I4"
    if ("C32", 4, 0) in c3:
        keys += [("C32", 4, 0), ("C32", 4, 1)]
        opts += " U V"
    q = solve(r, c3, keys, opts)
    rem = sub(r, c3, q)
    p = combine(r, p, q)
    return p, rem, sub(r, subset(c, 4), p)


def highs():
    r, c = conic(None, 4)
    R, n, b = r.get("R n b02")
    assert all(i <= 2 for _, i, _ in subset(c, 2))
    p, rem, d = lower(r, c)
    assert not p["b11"] and p["b20"] == p["b02"]+R-r.one/2
    assert set(rem) == {("C32", 2, 0), ("Q3", 0, 0)}
    # Before solving Q3 and C32, the C32 row has no higher modes.
    base = sub(r, {"C32": sum((z*r.k**max(i, 0)*r.L**max(-i, 0)*r.g["S"]**s
                      for (label, i, s), z in c.items() if label == "C32"), r.z)},
               dict(b20=b+R-r.one/2, b11=p["b11"]))
    assert all(i <= 2 for _, i, _ in coefficients(r, base))
    L = 4*n**3*(2*R-1)*(R-1)**2/5
    H = rem["C32", 2, 0]
    expected = {
        ("Q4", 4, 0): -(2*R+3)*n*L - (2*R-1)*(6*R+7)*n**3*H/5,
        ("C42", 4, 0): L - n**2*(2*R-1)**2*H/5,
        ("C43", 4, 1): -L/3 + 4*R*(2*R-1)*n**2*H/15,
    }
    assert {k: f for k, f in d.items() if k[1] >= 4} == expected
    print("Generic high rows modulo C32 match L*( -(2R+3)n, 1, -1/3 ).")
    r, c = conic(-1, 4, [(2, 2, "U V")])
    _, rem, d = lower(r, c)
    assert d["C42", 4, 0] + 9*r.n**2*rem["C32", 2, 0]/5 == -48*r.n**3/5
    print("R=-1 leaves C42[k^4]=-48 n^3/5 even with both second harmonics.")


def first_harmonic(sign):
    r, c = conic(fmpq(sign, 2), 4, [
        (1, 1, "U1 V1"), (2, 2, "U V"), (3, 1, "Ua Va"), (3, 3, "U3 V3")])
    p, rem, d = lower(r, c)
    assert not p["U"] and not p["V"]
    sol = solve(r, d, [("C42", 6, 0), ("C42", 6, 1)], "U3 V3")
    assert not sol["U3"] and not sol["V3"]
    v, n = r.get("V1 n")
    q = r.sub(d["Q4", 4, 0], **sol)
    c2 = r.sub(d["C42", 4, 0], **sol)
    if sign == 1:
        assert not p["U1"] and q == 6*v*n**3/5
        print("R=1/2 forces beta1, beta2 and mode 3 of beta3 to vanish.")
    else:
        H = rem["C32", 2, 0]
        assert q == n**3*(8*H+36*n+38*v)/5
        assert c2 == -n**2*(8*H+36*n-7*v)/10
        print("R=-1/2 would require 36n+38V1=36n-7V1=0.")


def resonant_three():
    for j in (1, 3):
        for sign in (-1, 1):
            R = fmpq(sign*j, 4)
            r, c = conic(R, 4, [(3, j, "U V")])
            p, rem, d = lower(r, c)
            # The two phases appear separately in C42. Solve for both and
            # check C43 modulo the necessary C32. No division by a frequency
            # polynomial or profile except powers of n and A.
            sol = solve(r, d, [("C42", 4, 0), ("C42", 4, 1)], "U V")
            assert not sol["U"]
            H = rem["C32", 2, 0]
            w = r.sub(d["C43", 4, 1], **sol) % H
            if R == fmpq(3, 4):
                assert not w and not (sol["V"]-r.n**3/144) % H
                assert not r.sub(d["Q4", 4, 0], **sol) % H
                print("R=3/4 leaves U=0, V=n^3/144.")
            else:
                assert len(w) == 1 and (w // r.n**3)*r.n**3 == w
                assert (w // r.n**3).is_constant()
                print("R="+str(R), "remaining C43[k^4 S]", w)


def solve4(r, e):
    return solve(r, e, [("Q4", 0, 0), ("Q4", 2, 0), ("C42", 0, 0),
                        ("C42", 2, 0), ("C43", 0, 0), ("C43", 2, 0)],
                 "e40 e22 e04 pp2 e13 e31")


def saturated(f, factors):
    assert f
    for s in factors:
        while True:
            g, rem = divmod(f, s)
            if rem:
                break
            f = g
    return f/f.leading_coefficient()


def project(r, rows, ratio):
    """Use x=n^2, u=I2/n. Every polynomial has uniform parity under
    (I2,n) -> (-I2,-n). Optional u guard only in the matching case.
    """
    R = fmpq_mpoly_ctx.get(("x", "A", "u"), Ordering.lex)
    x, a, u = R.gens()
    guards = [a, a-1, a+1] + ([u] if ratio == 1 else [])

    def convert(f):
        val = {}
        for m, b in f.to_dict().items():
            exp = {s: int(i) for s, i in zip(r.names, m) if i}
            assert exp.keys() <= {"n", "h", "A", "Z", "I2"}
            i = int(m[r.idx["I2"]])
            j = int(m[r.idx["n"]]-m[r.idx["h"]])+i
            k = int(m[r.idx["A"]]-m[r.idx["Z"]])
            assert (j, k, i) not in val
            val[j, k, i] = b
        lo = min(j for j, _, _ in val)
        left = min(k for _, k, _ in val)
        assert all(not (j-lo) % 2 for j, _, _ in val)
        p = R.from_dict({((j-lo)//2, k-left, i): b for (j, k, i), b in val.items()})
        return saturated(p, guards+[x])

    F, D, H, K = map(convert, rows)
    print("R="+str(ratio), "degrees (x,A,u)", [p.degrees() for p in [F, D, H, K]])
    b, c, d = [saturated(F.resultant(q, 0), guards) for q in (D, H, K)]
    assert all(p.degrees()[0] == 0 for p in (b, c, d))
    left, right = [saturated(b.resultant(q, 2), guards) for q in (c, d)]
    g = saturated(left.gcd(right), guards)
    expected = {1: a*a+1, fmpq(1, 2): a*a+fmpq(9, 4), fmpq(3, 4): R.constant(1)}
    assert g == expected[ratio], g
    print("  after x", [p.degrees()[1:] for p in [b, c, d]],
          "after u", [p.degrees()[1] for p in [left, right]], "gcd", g)


def detached(m):
    R = fmpq(1, 2) if m == 1 else fmpq(3, 4)
    modes = [(3, m, "U V")]
    if m == 1:
        modes += [(4, 2, "U2 V2"), (4, 4, "U4 V4")]
    r, c = conic(R, 5 if m == 1 else 4, modes)
    p, rem, e = lower(r, c)
    if m == 3:
        uv = dict(U=r.z, V=r.n**3/144)
        e = sub(r, e, uv)
    t = solve4(r, e)
    f = sub(r, e, t)
    rows = [rem["C32", 2, 0], rem["Q3", 0, 0]]
    if m == 3:
        rows.extend([f["Q4", -2, 0], f["C43", 2, 1]])
    else:
        uv = solve(r, f, [("C42", 2, 1), ("Q4", -2, 0)], "U V")
        assert not uv["U"]
        p = combine(r, p | t, uv)
        rows.append(r.sub(f["C43", 2, 1], **uv))
        top = sub(r, subset(c, 5), p)
        v4 = solve(r, top, [("C52", 8, 0)], "V4")
        assert not v4["V4"]
        rows.append(r.sub(top["C52", 4, 0], **v4))
    project(r, rows, R)


def matched():
    r, c = conic(1, 5, [(2, 2, "U V"), (4, 2, "U2 V2"), (4, 4, "U4 V4")])
    lo = subset(c, 2) | subset(c, 3)
    p = solve(r, lo, [("Q2", 2, 0), ("Q2", 2, 1)], "b20 b11")
    p = combine(r, p, solve(r, sub(r, lo, p), [("Q3", -2, 0), ("Q2", 0, 0)], "b02 pp"))
    mid = sub(r, lo, p)
    p = combine(r, p, solve(r, mid, list(mid), "U V c30 c21 c12 I4"))
    assert not sub(r, lo, p)
    A, i, n, Z = r.get("A I2 n Z")
    assert not p["U"] and p["V"] == n*(1-2*A*i**2)/4
    assert p["b20"]-p["b02"] == r.one/2 and not p["b11"] and not p["c21"]
    assert p["pp"] == (A**2-1)*n**2*i**2 + 2*n*i - A*n**2/2
    print("R=1 lower beta2 forced to U=0, V=n(1-2A I2^2)/4.")
    e = sub(r, subset(c, 4), p)
    p4 = solve4(r, e)
    rem = sub(r, e, p4)
    F = (A**2-1)*(12*A*i**4*n+4*A*i**2*n**3-8*i**3*n**2+8*i**2*n-2*n**3)-3*A*n+8*i
    assert not r.red(rem["Q4", -4, 0]-2*n*Z*i**2*F/5)
    assert not r.red(rem["Q4", -2, 0]-n*Z*(2*A*i**2-5)*F/10)
    assert set(rem) == {("Q4", -4, 0), ("Q4", -2, 0), ("C43", 2, 1)}
    top = sub(r, subset(c, 5), p | p4)
    keys = [("C52", 4, 0), ("C52", 2, 0), ("C52", 0, 0),
            ("C53", 2, 1), ("C54", 0, 0), ("Q5", 2, 0)]
    t = solve(r, top, keys, "V4 g50 I6 V2 g14 g32")
    rows = [F, rem["C43", 2, 1], r.sub(top["Q5", -4, 0], **t),
            r.sub(top["Q5", 0, 0], **t)]
    project(r, rows, 1)


def main():
    if COMPARE:
        print("Comparing all terminal and shape coefficients with Q5.")
    generic()
    tilt()
    highs()
    first_harmonic(-1)
    first_harmonic(1)
    resonant_three()
    detached(3)
    detached(1)
    matched()
    print("PASS. All conic exclusions verified over Q.")


if __name__ == "__main__":
    main()
