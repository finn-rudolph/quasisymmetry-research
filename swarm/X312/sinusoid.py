"""Reduce the last real pullback in X152 K and O to one chart and two resultants.

SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/sinusoid.py
Uses X152's own pullback at first=True. All later arithmetic is over Q.
"""
import sys
import traceback
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq_poly

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X152"))
from pull import rows, group


def homogeneous(a, p, ctx):
    """u=1/g, W=W_old/g, d=(1-2D)/g. Multiply by u**degree."""
    degree = max(sum(t[a.idx[s]] for s in ("W", "D", "g")) for t in p.to_dict())
    out = {}
    for t, b in p.to_dict().items():
        assert all(not e or s in ("W", "g", "D", "v", "m") for s, e in zip(a.names, t))
        v, m, W, g, D = (t[a.idx[s]] for s in ("v", "m", "W", "g", "D"))
        x = degree-W-D-g
        out[v, m, W, x, D] = b
    assert len(out) == len(p)
    v, m, W, u, d = ctx.gens()
    return ctx.from_dict(out).compose(v, m, W, u, (u-d)/2)


def strip(p, units):
    if not p:
        return p
    for z in units:
        assert z and not z.is_constant()
        while True:
            q, r = divmod(p, z)
            if r:
                break
            assert p == q*z
            p = q
    return p/p.leading_coefficient()


def get(p, i, k):
    return p.context().from_dict({t[:i]+(0,)+t[i+1:]: b
                                 for t, b in p.to_dict().items() if t[i] == k})


def red(p, h, i, units):
    """Pseudo-reduce by h, checking that the leading coefficient is a unit."""
    d = h.degrees()[i]
    assert d >= 1
    a = get(h, i, d)
    assert a and strip(a, units).is_constant()
    x = p.context().gens()[i]
    while p and p.degrees()[i] >= d:
        k = p.degrees()[i]
        p = a*p-get(p, i, k)*x**(k-d)*h
        assert not p or p.degrees()[i] < k
    return strip(p, units)


def lower():
    ctx = fmpq_mpoly_ctx.get(("v", "m", "W", "u", "d"))
    v, m, W, u, d = ctx.gens()
    units = [v, m, v-1, 4*m+1, u]
    a, f = rows(True)
    # Eliminate at t^5 and t^4. Keep each whole numerator at one scale.
    for j, s in [(5, "c12"), (4, "I")]:
        r = f["C32", j]
        b = r.derivative(a.idx[s])
        assert b and strip(b, [a.g["g"]]).is_constant()
        assert all(p.degrees()[a.idx[s]] <= 1 for p in f.values())
        print("  pivot", s, b)
        f = {k: b*p-p.derivative(a.idx[s])*r for k, p in f.items()}
        assert all(not p.derivative(a.idx[s]) for p in f.values())
    t = a.g["t"]
    out = {}
    for k in ("Q2", "C32", "Q3"):
        p = sum(t**j*y for (l, j), y in f.items() if k == l)
        i = 0
        while p:
            old = p
            p, x = divmod(p, a.L)
            assert old == p*a.L+x and x.degrees()[a.idx["t"]] <= 1
            for h, z in group(a, x, {"t": 1}).items():
                r = homogeneous(a, z.subs(dict(t=1)), ctx)
                if r:
                    out[k, i, h] = strip(r, units)
            i += 1
    pivot = out["Q2", 0, 0]
    assert pivot.degrees()[4] == 1
    print("  pivot d", get(pivot, 4, 1))
    out = {k: red(p, pivot, 4, units) for k, p in out.items()}
    return ctx, units, {k: p for k, p in out.items() if p}


def as_poly(p):
    t = [0]*(int(p.degrees()[0])+1)
    for (i, j, k, l, r), c in p.to_dict().items():
        assert j == k == l == r == 0
        t[i] = c
    return fmpq_poly(t)


def resultant(p, q):
    """Verify by degree-bounded interpolation over Q, at full-degree fibers."""
    result = as_poly(p.resultant(q, 2))
    t, u = (int(f.total_degree()) for f in (p, q))
    m, n = (int(f.degrees()[2]) for f in (p, q))
    bound = t*n+u*m-m*n
    assert result and result.degree() <= bound
    a, b = ([as_poly(get(f, 2, i)) for i in range(int(f.degrees()[2])+1)]
            for f in (p, q))
    hits = 0
    for x in range(bound+t+u+2):
        if not a[-1](x) or not b[-1](x):
            continue
        r = fmpq_poly([s(x) for s in a]).resultant(fmpq_poly([s(x) for s in b]))
        assert r == result(x)
        hits += 1
        if hits > bound:
            break
    assert hits > bound
    print("  Sylvester size", m+n, "degree", result.degree(), "checked at", hits, "points")
    return result


def test():
    ctx, units, data = lower()
    v, m, y, u, d = ctx.gens()  # W slot now reused for the new coordinate y
    p0 = data["Q2", 0, 1]
    assert p0.subs({"m": 0}) == v*(y+4*v)**2/512
    data = {k: strip(z.compose(v, m, m*(y-8*v)-4*v, u, d), units)
            for k, z in data.items()}
    p = data["Q2", 0, 1]
    q = 4*v**2-5*v+2
    A = (y-4)**2+16*(q-1)
    B = 4*v*A-y**2
    assert 256*p == v*A+m*B
    assert q-1 == (v-1)*(4*v-1)
    assert (4*m+1)*B+y**2 == 1024*p
    print("  256 P =", 256*p)
    units += [B, A, y, 24*v-7, q]
    data = {k: red(z, p, 1, units) for k, z in data.items()}
    h = data["Q2", 1, 0]
    assert h.degrees()[3] == 2
    assert 1572864*get(h, 3, 2) == (v-1)*(24*v-7)*B**2
    print("  quadratic pivot verified")
    data = {k: red(z, h, 3, units) for k, z in data.items()}
    keys = [("Q3", 3, 1), ("Q3", 3, 0), ("Q3", 4, 0)]
    assert {k for k, z in data.items() if z} == set(keys)
    L = [data[k] for k in keys]
    assert all(p.degrees()[3] == 1 for p in L)
    print("  linear remainders", [(k, len(p)) for k, p in zip(keys, L)])
    def det(r, s):
        return strip(get(r, 3, 0)*get(s, 3, 1)-get(r, 3, 1)*get(s, 3, 0), units)
    F, D = det(L[0], L[1]), det(L[0], L[2])
    r, s = get(L[1], 3, 0), get(L[1], 3, 1)
    H = strip(get(h, 3, 2)*r**2-get(h, 3, 1)*r*s+get(h, 3, 0)*s**2, units)
    for z in (F, D, H):
        assert z and z.degrees()[1] == z.degrees()[3] == z.degrees()[4] == 0
        print("  degrees in v, y and total", z.degrees()[0], z.degrees()[2],
              z.total_degree(), "terms", len(z))
    left = resultant(F, H)
    right = resultant(F, D)
    gcd, c, e = left.xgcd(right)
    assert c*left+e*right == gcd
    target = v**27*(v-1)**34*q**24*(2*v-1)*(4*v-1)**2*(27*v**2-33*v+14)**2
    assert gcd == as_poly(target/target.leading_coefficient())
    print("  monic gcd checked by Bezout. Degree", gcd.degree())
    print("PASS. Real sinusoid. No split at 4vm+v-m=0.")


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        test()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

