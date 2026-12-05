"""X88 referee: Hilbert functions and ideal checks for the own-engine generators (own.py output).

Singular (ordering Dp, first Hilbert series; the referee's own conversion to Hilbert values), and, solver-free,
ranks of Macaulay matrices mod p with python-flint. Modes: top | boundary | sample | macaulay | compare
"""
import json
import sys
from math import comb
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx, nmod_mat
from qslib import singular

OUT = Path(__file__).resolve().parent


def load(path, names=None):
    data = json.loads(Path(path).read_text())
    if isinstance(data, list):
        data = {"names": names, "polys": data}
    ring = fmpq_mpoly_ctx.get(tuple(data["names"]))
    polys = [ring.from_dict({tuple(map(int, k.split(","))): fmpq(*map(int, (v + "/1").split("/")[:2]))
                             for k, v in p.items()}) for p in data["polys"]]
    return ring, polys, data


def hf_from_series(num, nvars, n):
    return sum(q * comb(n - k + nvars - 1, nvars - 1) for k, q in enumerate(num) if n - k >= 0)


def run(src, timeout=900):
    r = singular.run(src, timeout=timeout, max_rss_gb=2.4)
    print(r.summary(), flush=True)
    if not r.ok:
        print(r.error_lines, r.fatal_lines)
        raise SystemExit(3)
    return r.values


def hilbert_report(values, key, nvars):
    num = [int(x) for x in values[key].split(",")]
    while num and num[-1] == 0:
        num.pop()
    vals = [hf_from_series(num, nvars, n) for n in range(0, 41)]
    slope = vals[40] - vals[39]
    const = vals[40] - slope * 40
    assert all(vals[n] == slope * n + const for n in range(25, 41)), "not linear by n=25"
    first = min(n for n in range(41) if all(vals[m] == slope * m + const for m in range(n, 41)))
    print(f"{key}: Hilbert polynomial {slope}n + {const}; Hilbert function = polynomial from n = {first}; "
          f"HF(4..14) = {vals[4:15]}", flush=True)
    return slope, const, vals


def mode_top():
    ring, polys, _ = load(OUT / "own_top_1.json", ("a", "u", "v", "w", "h"))
    names = ring.names()
    src = [singular.ring(0, names, order="Dp"), singular.ideal(polys, names),
           "ideal B = std(I);",
           singular.emit("hs", "hilb(B,1)"), singular.emit("dim", "dim(B)"),
           singular.emit("h9", "reduce(h^9,B)==0"), singular.emit("h10", "reduce(h^10,B)==0"),
           "ideal Bh = std(B+ideal(h)); ",
           singular.emit("hsh", "hilb(Bh,1)"),
           "ring s = 0,(a,u,v,w),Dp; map f = r, a,u,v,w,1; ideal A = std(f(I));",
           singular.emit("affine", "string(A)")]
    v = run("\n".join(src))
    print("dimension (affine cone)", v["dim"], "; h^9 in I:", v["h9"], "; h^10 in I:", v["h10"])
    print("affine chart h=1 ideal:", v["affine"][:200])
    hilbert_report(v, "hs", 5)
    hilbert_report(v, "hsh", 5)


def mode_compare():
    """Own top ideal versus X88's generators (X88's top.py, imported here only for this comparison)."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from top import limit_generators
    ring, x88 = limit_generators()
    names = ring.names()
    _, own, _ = load(OUT / "own_top_1.json", names)
    own = [ring.from_dict(dict(zip(p.monoms(), p.coeffs()))) for p in own]
    src = [singular.ring(0, names), singular.ideal(own, names, name="I"), singular.ideal(x88, names, name="J"),
           "ideal BI = std(I); ideal BJ = std(J);",
           singular.emit("J_in_I", "size(reduce(J,BI))"), singular.emit("I_in_J", "size(reduce(I,BJ))")]
    v = run("\n".join(src))
    print("X88 top generators reduce to zero modulo own ideal (nonzero count):", v["J_in_I"])
    print("own top generators reduce to zero modulo X88 ideal (nonzero count):", v["I_in_J"])
    same = [i for i, (p, q) in enumerate(zip(own, x88)) if p == q]
    print("generator-by-generator identical (own index list):", same)


def mode_boundary():
    ring, faces, data = load(OUT / "own_boundary_3.json")
    names = ring.names()                       # a u v e G
    a, u, v, e, G = ring.gens()
    s = u + v
    f0 = faces[0]
    at0 = f0.compose(ring.constant(0), u, v, e, G)
    print("first face at a=0 equals 16 (u s - e)(e + v s):", at0 == 16 * (u * s - e) * (e + v * s))
    for root in (u * s, -v * s):
        zero = all(not f.compose(ring.constant(0), u, v, root, G) for f in faces)
        print("all 24 faces vanish on the conic a=0, e =", root, ":", zero)
    cover = fmpq_mpoly_ctx.get(("a", "u", "v", "w", "G"))
    A, U, V, W, GG = cover.gens()
    cpolys = [f.compose(A, U, V, 2 * W * W, GG, ctx=cover) for f in faces]
    for tag, params, extra in (("generic", ("G",), ""), ("zero", (), "number G = 0;")):
        src = [singular.ring(0, ("a", "u", "v", "w"), order="Dp", params=params), extra,
               singular.ideal(cpolys, cover.names()), "ideal B = std(I);",
               singular.emit("hs", "hilb(B,1)"), singular.emit("dim", "dim(B)")]
        vals = run("\n".join(src))
        print(tag, "dimension", vals["dim"])
        hilbert_report(vals, "hs", 4)
    # chart a = 1 over Q[u,v,e,G]: compare with 3(u+v)-4G, 2e-(u-v), uv
    chart = fmpq_mpoly_ctx.get(("u", "v", "e", "G"))
    cu, cv, ce, cG = chart.gens()
    dehom = [f.compose(chart.constant(1), cu, cv, ce, cG, ctx=chart) for f in faces]
    target = [3 * (cu + cv) - 4 * cG, 2 * ce - (cu - cv), cu * cv]
    src = [singular.ring(0, chart.names()), singular.ideal(dehom, chart.names(), name="I"),
           singular.ideal(target, chart.names(), name="J"), "option(redSB); ideal BI = std(I); ideal BJ = std(J);",
           singular.emit("I_in_J", "size(reduce(I,BJ))"), singular.emit("J_in_I", "size(reduce(J,BI))"),
           singular.emit("basis", "BI"), singular.emit("vd", "vdim(BI)")]
    vals = run("\n".join(src))
    print("a=1 chart: rows in (3(u+v)-4G, 2e-(u-v), uv):", vals["I_in_J"] == "0",
          "; converse:", vals["J_in_I"] == "0", "; basis", vals["basis"])


def mode_sample():
    ring, polys, data = load(OUT / "own_sample_3.json")
    names = ring.names()
    print("sample G =", data["G"])
    src = [singular.ring(0, names, order="Dp"), singular.ideal(polys, names), "ideal B = std(I);",
           singular.emit("hs", "hilb(B,1)"), "ideal Bh = std(B+ideal(h));", singular.emit("hsh", "hilb(Bh,1)"),
           "ring s = 0,(a,u,v,w),Dp; map f = r, a,u,v,w,1; ideal A = std(f(I));",
           singular.emit("affine", "string(A)"), singular.emit("vdim", "vdim(A)")]
    v = run("\n".join(src), timeout=1800)
    hilbert_report(v, "hs", 5)
    hilbert_report(v, "hsh", 5)
    print("affine chart: vdim", v["vdim"], "basis head", v["affine"][:120])


def mode_macaulay(p=1000003, degrees=(9, 10, 11, 12, 13)):
    ring, polys, _ = load(OUT / "own_top_1.json", ("a", "u", "v", "w", "h"))
    for n in degrees:
        cols = {}
        def mons(deg, nv=5):
            if nv == 1:
                yield (deg,)
                return
            for i in range(deg, -1, -1):
                for rest in mons(deg - i, nv - 1):
                    yield (i, *rest)
        for m in mons(n):
            cols[m] = len(cols)
        rows = []
        for g in polys:
            if not g:
                continue
            dg = sum(g.monoms()[0])
            if dg > n:
                continue
            terms = [(ex, int(co.p) * pow(int(co.q), -1, p) % p) for ex, co in zip(g.monoms(), g.coeffs())]
            for mult in mons(n - dg):
                row = {}
                for ex, co in terms:
                    row[cols[tuple(x + y for x, y in zip(ex, mult))]] = co
                rows.append(row)
        flat = [0] * (len(rows) * len(cols))
        for i, row in enumerate(rows):
            base = i * len(cols)
            for j, co in row.items():
                flat[base + j] = co
        M = nmod_mat(len(rows), len(cols), flat, p)
        del flat
        rk = M.rank()
        print(f"n={n}: {len(rows)} x {len(cols)} Macaulay matrix mod {p}, rank {rk}, HF = {len(cols) - rk}",
              flush=True)
        del M


if __name__ == "__main__" and sys.argv[1] != "locate":
    {"top": mode_top, "compare": mode_compare, "boundary": mode_boundary, "sample": mode_sample,
     "macaulay": mode_macaulay}[sys.argv[1]]()


def mode_locate(which, p=32003):
    """Mod p, dp: Hilbert polynomials of X, X cap {h=0}, the part at a != 0 (saturation by a), the affine chart."""
    if which == "sample":
        ring, polys, data = load(OUT / "own_sample_3.json")
    else:
        ring, polys, data = load(OUT / "own_top_1.json", ("a", "u", "v", "w", "h"))
    names = ring.names()
    src = [singular.ring(p, names), singular.ideal(polys, names, char=p), 'LIB "elim.lib";',
           "ideal B = std(I);", singular.emit("hs", "hilb(B,1)"),
           "ideal Bh = std(B+ideal(h));", singular.emit("hsh", "hilb(Bh,1)"),
           "ideal Sa = std(sat(B, ideal(a)));", singular.emit("hsa", "hilb(Sa,1)"),
           "ideal Sah = std(Sa+ideal(h));", singular.emit("hsah", "hilb(Sah,1)"),
           "ideal Sw = std(sat(B, ideal(a,u,v)));", singular.emit("hsw", "hilb(Sw,1)"),
           "ring s = " + str(p) + ",(a,u,v,w),dp; map f = r, a,u,v,w,1; ideal A = std(f(I));",
           singular.emit("vdim", "vdim(A)"), singular.emit("affine", "string(A[1])")]
    v = run("\n".join(src), timeout=1500)
    for key, label in (("hs", "X"), ("hsh", "X cap {h=0}"), ("hsa", "sat(X, a): part off a=0"),
                       ("hsah", "sat(X, a) cap {h=0}"), ("hsw", "sat(X, (a,u,v))")):
        num = [int(x) for x in v[key].split(",")]
        vals = [hf_from_series(num, 5, n) for n in range(60)]
        sl = vals[59] - vals[58]
        assert all(vals[n] - vals[n - 1] == sl for n in range(40, 60)), (label, "not linear")
        print(f"{label}: Hilbert polynomial {sl}n + {vals[59] - 59 * sl}", flush=True)
    print("affine chart h=1: vdim", v["vdim"], "first generator", v["affine"][:60])


if __name__ == "__main__" and sys.argv[1] == "locate":
    mode_locate(sys.argv[2])
