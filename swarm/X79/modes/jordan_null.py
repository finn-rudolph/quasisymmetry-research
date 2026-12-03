"""Reflection-symmetric, null meridional strain of a first angular Jordan field at i.

The helicity can be set to +1 by toroidal field reversal, conjugation, and d -> -d.
Hessian is diag(a,d)=(ell*d,d).  The only other free scalars are h2 and S1.
See nonzero_modes.md for scope and the proof of the triangular update.
"""

import argparse
import sys
from fractions import Fraction as Q
from pathlib import Path

LANE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LANE.parents[1]))
sys.path.insert(0, str(LANE / "axis"))
from design import Poly, compose, inverse_radius, mon
from higher import setup
from universal import Laurent, ell_power


def aux(W, A, Z):
    q, r = W.dx(), W.dy()
    T = q * (A.dy() + Z.dx()) - r * A.dx() * 2
    U = q * Z.dy() * 2 - r * (A.dy() + Z.dx())
    N = r * r * A.dx() - q * r * (A.dy() + Z.dx()) + q * q * Z.dy()
    return T, U, N


def integrate(ax, ay, n):
    return ay.hom(n-1).int_y() + mon(ax.get((n-1, 0), Poly.scalar(0)) / n, n)


def degree_update(m, W, ar, ai, zr, zi, S, V, h2, s1, d, source, odd_shear):
    zero = Poly.scalar(0)
    one = Poly.scalar(1)
    R, Ri = mon(1) + mon(1, 1), inverse_radius()
    tr, ur, nr = aux(W, ar, zr)
    ti, ui, ni = aux(W, ai, zi)
    ar += integrate(Ri + ti + R * nr.dx(), -zr * Ri + ui + R * nr.dy(), m-1)
    ai += integrate(mon(-2 * source, 0, 1) * Ri - tr + R * ni.dx(),
                    -zi * Ri + mon(2 * source) - ur + R * ni.dy(), m-1)
    zr += (-ar.dx() - nr).hom(m-2).int_y()
    zi += (-ai.dx() - ni).hom(m-2).int_y()
    tr, ur, nr = aux(W, ar, zr)
    ti, ui, ni = aux(W, ai, zi)
    cr = (tr.dy() - ur.dx() - zi.dx()*Ri + zi*Ri*Ri + ni.dy() + Ri*(2*source)).hom(m-2)
    ci = (ti.dy() - ui.dx() + zr.dx()*Ri - zr*Ri*Ri - nr.dy()).hom(m-2)

    n = m-2
    def slot(poly, j):
        return poly.get((n-j, j), zero)

    # Imaginary closure determines all mixed coefficients of W_m.
    top = Poly()
    for (i, j), value in ci.items():
        if odd_shear is None:
            assert j % 2 == 1
        top += mon(-value / (4*(i+1)*(j+1)), i+1, j+1)
    wh = mon(-(m-1)*d/8, m-2, 2)
    re = cr + (top.dx().dx() - top.dy().dy()) * 2
    reh = (wh.dx().dx() - wh.dy().dy()) * 2 - mon(m-1, m-2)
    gh = wh.dx().dx() + wh.dy().dy()

    q, r = W.dx(), W.dy()
    grad = q*q+r*r
    gs = (top.dx().dx() + top.dy().dy() - Ri*q + compose(S, W)*(1+grad)
          + compose(V, W)*(R*R-1-grad)).hom(n)
    if odd_shear is not None:
        # Only used at d=1, the double-root cubic step. The uncoupled
        # real h-column in W_m is -x^(m-1)y/4 at every step.
        wo = mon(-one/4, m-1, 1)
        go = wo.dx().dx()
        co = go*2 + mon((m-1)*(m-2)*d, m-3, 1)
        hh = odd_shear if m==3 else -slot(re,1)/slot(co,1)
        top += wo*hh
        re += co*hh
        gs += go*hh
        zr += mon(hh, m-1)
    pc = mon(1) if m % 2 == 0 else mon(2, 1)
    k = (m-2)//2
    for _ in range(k):
        pc *= W.hom(2)

    if m == 3:
        h = h2
        prof = (slot(re-2*gs, 0) + h*slot(reh-2*gh, 0)) / (2*slot(pc,0))
    elif m == 4:
        prof = s1
        h = -(slot(re+2*gs, 2) + 2*prof*slot(pc, 2)) / slot(reh+2*gh, 2)
    else:
        h = -slot(re, 2) / slot(reh, 2)
        j = n - (n % 2)
        if m % 2:
            prof = -(slot(gs, j) + h*slot(gh, j)) / slot(pc, j)
        else:
            prof = -(slot(re+2*gs, j) + h*slot(reh+2*gh, j)) / (2*slot(pc,j))
    top += wh*h
    zi += mon(h, m-1)
    gs += gh*h + pc*prof
    re += reh*h
    (S if m % 2 == 0 else V)[k] = prof

    top += mon(-slot(gs, 0)/(m*(m-1)), m)
    re += mon(-2*slot(gs, 0), n)
    gs += mon(-slot(gs, 0), n)
    if m % 2 == 0 or odd_shear is not None:
        top += mon(-slot(gs, n)/(m*(m-1)), 0, m)
        re += mon(2*slot(gs, n), 0, n)
        gs += mon(-slot(gs, n), 0, n)
    rem = [(m, kind, j, val) for kind, poly in [("curl",re),("gs",gs)]
           for (_, j), val in sorted(poly.items()) if val]
    return W+top, ar, ai, zr, zi, rem


def make(n, cast, ell, h2, d, s1, odd_shear=None):
    Poly.scalar = staticmethod(cast)
    Poly.degree = n
    a = ell*d
    source = (1-a+d)/2
    W = mon(a/2, 2) + mon(d/2, 0, 2)
    ar, ai = mon(1, 1), mon(2*source, 0, 1)
    zr, zi = mon(-1, 0, 1), mon(2-2*source, 1)
    S = [cast(0)] * n
    V = S.copy()
    S[0] = -a-d
    defects = []
    for m in range(3, n+1):
        Poly.degree = m
        W, ar, ai, zr, zi, rows = degree_update(m, W, ar, ai, zr, zi, S, V, h2, s1, d, source, odd_shear)
        defects.extend(rows)
    return W, ar, ai, zr, zi, S, V, defects


def verify(n, a, d, result):
    """Verify every reported slot with the undifferentiated cylindrical equations."""
    W, ar, ai, zr, zi, S, V, defects = result
    Poly.degree = n+2
    source = (1-a+d)/2
    R, Ri = mon(1)+mon(1,1), inverse_radius()
    tr, ur, nr = aux(W,ar,zr)
    ti, ui, ni = aux(W,ai,zi)
    br = R*ni-ai+mon(source,0,1)
    bi = ar+mon(Q(1,2))-R*nr
    urad = br.dx()-br*Ri-ai*Ri-mon(source,0,1)*Ri-tr
    virad = bi.dx()-bi*Ri+ar*Ri-Ri*Q(1,2)-ti
    uax = br.dy()-zi*Ri+source-ur
    viax = bi.dy()+zr*Ri-ui
    q,r = W.dx(),W.dy()
    slope = q*q+r*r
    gs = q.dx()+r.dy()-q*Ri+compose(S,W)*(1+slope)+compose(V,W)*(R*R-1-slope)
    # i times each original mixed strain remainder is the discrepancy in
    # the reconstructed A derivative; their crossed derivatives equal -C.
    target = {label: Poly({(m-2-j,j):v for m,kind,j,v in defects if kind==label and v})
              for label in ["gs","curl"]}
    assert not gs.tr(n-2)-target["gs"]
    assert not (urad.dy()-uax.dx()).tr(n-2)+target["curl"]
    assert not (virad.dy()-viax.dx()).tr(n-2)
    assert not (ar.dx()+zr.dy()+nr).tr(n-2)
    assert not (ai.dx()+zi.dy()+ni).tr(n-2)


def main():
    par = argparse.ArgumentParser()
    par.add_argument("--n", type=int, default=7)
    par.add_argument("--ell", type=Q, help="fix the elongation; 1 means round")
    par.add_argument("--d", type=Q, help="fix signed normalized Hessian scale")
    par.add_argument("--p", type=int, default=0)
    par.add_argument("--asymmetric-resonance", action="store_true", help="allow the odd cubic at d=1")
    par.add_argument("--std", action="store_true")
    par.add_argument("--seconds", type=int, default=15)
    opts = par.parse_args()
    names = ["ell", "h", "d", "s"]
    if opts.asymmetric_resonance:
        if opts.d != 1:
            par.error("the asymmetric resonance chart requires --d 1")
        names.insert(0, "k")
    if opts.ell is not None:
        names.remove("ell")
    if opts.d is not None:
        names.remove("d")
    raw, roots = setup(names, opts.p)
    if opts.d is None:
        Laurent.cast_poly = staticmethod(raw)
        Laurent.gen = roots[-2]
        ell_power.cache_clear()
        cast = Laurent.cast
    else:
        cast = raw
    var = dict(zip(names, map(cast, roots)))
    ell = cast(opts.ell) if opts.ell is not None else var["ell"]
    d = cast(opts.d) if opts.d is not None else var["d"]
    W, ar, ai, zr, zi, S, V, rem = make(opts.n, cast, ell, var["h"], d, var["s"],var.get("k"))
    vals = (opts.ell if opts.ell is not None else Q(2), Q(3),
            opts.d if opts.d is not None else Q(2), Q(4))
    test = make(opts.n, Q, *vals, Q(5) if opts.asymmetric_resonance else None)
    verify(opts.n, vals[0]*vals[2], vals[2], test)
    print("direct original strain, crossed derivatives, and GS defects: PASS",flush=True)
    ref = {(m,kind,j): value for m,kind,j,value in test[-1]}
    pt = {key: int(q) if q.denominator == 1 else q for key,q in zip(["ell","h","d","s"],vals) if key in names}
    if opts.asymmetric_resonance:
        pt["k"] = 5
    def unwrap(v):
        return (v.f, v.shift) if opts.d is None else (v, 0)
    polys = []
    for m, kind, j, v in rem:
        f, shift = unwrap(v)
        assert f.subs(pt) == raw(ref.get((m,kind,j),0)/vals[2]**shift)
        polys.append(f)
        print(m, kind, j, "terms", len(f), "degree", int(f.total_degree()), "d shift", shift, flush=True)
    if opts.std:
        from qslib import singular
        allnames = names+["inv"]
        v0, _ = unwrap(V[0])
        guard = v0
        if opts.d is None:
            guard *= Laurent.gen
        if opts.ell is None:
            guard *= roots[names.index("ell")]
        script = (singular.ring(opts.p, allnames)+singular.ideal(polys)+"I=I,inv*("
                  +singular.poly(guard)+")-1; ideal G=std(I);"+singular.emit("G","G"))
        result = singular.run(script, timeout=opts.seconds, max_rss_gb=1.7)
        print(result.summary(), flush=True)
        if not result.ok:
            print("UNFINISHED: no basis returned", flush=True); raise SystemExit(3)
        print("basis", result.value("G"), flush=True)
    print("PASS", flush=True)


if __name__ == "__main__":
    main()
