"""X89 brief writer's first test: is the generic affine velocity fibre empty at special profiles, and where does the
boundary excess sit?

Generators: the X88 referee's own engine (swarm/X88/review/own.py, raw rows only), the 24 rows (8 outputs, charged
derivatives of orders 0, 1, 2) at a random numeric position and numeric profiles, delta = 1, eta = 2 w^2, homogenized
to X88's nominal velocity degrees in (a, u, v, w, h).
Modes:
  gen <case> [posseed]   write swarm/X89/scratch/brief_out/<case>.json
  test <case> [p]        mod p: Hilbert polynomials of X, X cap {h=0}, I:h^k (k = 1..), part off a = 0, affine vdim
  locate <case> [p]      mod p: primary decomposition of I:h (support and length of the excess)
CLAIM level (mod p, one random position per case).
"""
import json
import random
import sys
from math import comb
from pathlib import Path

from flint import fmpq

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
import own  # noqa: E402
from qslib import singular  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "scratch" / "brief_out"   # regenerable (gen mode), not in git
PROF = own.PROF   # hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG


def rnd_prof(seed):
    r = random.Random(seed)
    return {p: fmpq(r.randint(-50, 50), r.randint(1, 9)) for p in PROF}


def case(name):
    name = name.split("@")[0]    # "<case>@<posseed>": the same profiles at another position
    base = rnd_prof(1000 + sum(map(ord, name)))
    zero = {p: fmpq(0) for p in PROF}
    if name.startswith("rand"):
        return base
    if name == "omF4":
        return dict(base, omF=fmpq(4))
    if name == "hF0":
        return dict(base, hF=fmpq(0))
    if name == "hF0_omF4":
        return dict(base, hF=fmpq(0), omF=fmpq(4))
    if name == "zero_but_omF":
        return dict(zero, omF=base["omF"])
    if name == "zero_but_hF_omF":
        return dict(zero, hF=base["hF"], omF=base["omF"])
    if name == "zero":
        return zero
    if name == "zero_omF4":
        return dict(zero, omF=fmpq(4))
    if name == "lower_only":     # level-4 constants random, level-5 ones (hFFF, hFFFF, m***) zero
        return dict(base, hFFF=fmpq(0), hFFFF=fmpq(0), mFFF=fmpq(0), mFFG=fmpq(0), mFGG=fmpq(0), mGGG=fmpq(0))
    if name == "mp1":            # X78: m = p = 1 needs omF = 4 and lFG = -2 omG
        return dict(base, omF=fmpq(4), lFG=-2 * base["omG"])
    if name == "mp1_hF0":
        return dict(base, omF=fmpq(4), lFG=-2 * base["omG"], hF=fmpq(0))
    if name == "kpole":          # X73 curvature-end alternative 3 (omF = 40/9 branch)
        omF = fmpq(40, 9)
        return dict(base, omF=omF, lFG=-omF * base["omG"] / 2, mFGG=-base["lGG"] * omF)
    raise SystemExit(f"unknown case {name}")


def gen(name, posseed=7):
    prof = case(name)
    r = random.Random(posseed)
    pos = {k: fmpq(r.choice([-1, 1]) * r.randint(1, 30), r.randint(1, 7)) for k in own.POS}
    F = own.Field(prof, fmpq(1))
    gens = []
    for row, m, ders in F.outputs():
        d0 = own.TABLE_D[row]
        for j, f in enumerate(ders):
            gens.append(own.to_hom(f, d0 + j, pos))
    G = (prof["omF"] - 4) / (16 * pos["t"] * pos["c"] * pos["d"])
    path = OUT / f"{name}.json"
    path.write_text(json.dumps({"names": own.HR.names(), "case": name, "G": str(G),
                                "profiles": {k: str(v) for k, v in prof.items()},
                                "pos": {k: str(v) for k, v in pos.items()},
                                "polys": [{",".join(map(str, ex)): str(co) for ex, co in zip(g.monoms(), g.coeffs())}
                                          for g in gens]}))
    print("wrote", path, "G =", G, "pos", {k: str(v) for k, v in pos.items()})


def load(name):
    data = json.loads((OUT / f"{name}.json").read_text())
    from flint import fmpq_mpoly_ctx
    ring = fmpq_mpoly_ctx.get(tuple(data["names"]))
    polys = [ring.from_dict({tuple(map(int, k.split(","))): fmpq(*map(int, (v + "/1").split("/")[:2]))
                             for k, v in p.items()}) for p in data["polys"]]
    return ring, polys, data


def hp(num, nv=5):
    vals = [sum(q * comb(n - k + nv - 1, nv - 1) for k, q in enumerate(num) if n - k >= 0) for n in range(80)]
    sl = vals[79] - vals[78]
    if not all(vals[n] - vals[n - 1] == sl for n in range(50, 80)):
        return "not linear by 50"
    return f"{sl}n + {vals[79] - 79 * sl}"


def run(src, timeout=1500):
    r = singular.run(src, timeout=timeout, max_rss_gb=2.4)
    print(r.summary(), flush=True)
    if not r.ok:
        print(r.reason, r.error_lines, r.fatal_lines)
        raise SystemExit(3)
    return r.values


def test(name, p=32003, kmax=12):
    ring, polys, data = load(name)
    names = ring.names()
    print("case", name, "G", data["G"], "profiles", data["profiles"])
    src = [singular.ring(p, names), singular.ideal(polys, names, char=p), 'LIB "elim.lib";',
           "ideal B = std(I);", singular.emit("hs", "hilb(B,1)"),
           "ideal Bh = std(B+ideal(h));", singular.emit("hsh", "hilb(Bh,1)"),
           "ideal Sa = std(sat(B, ideal(a)));", singular.emit("hsa", "hilb(Sa,1)"),
           "ideal C = B;"]
    for k in range(1, kmax + 1):
        src += [f"C = std(quotient(C, ideal(h)));", singular.emit(f"q{k}", "hilb(C,1)")]
    src += ["ring s = " + str(p) + ",(a,u,v,w),dp; map f = r, a,u,v,w,1; ideal A = std(f(I));",
            singular.emit("vdim", "vdim(A)"), singular.emit("affine", "string(A[1])")]
    v = run("\n".join(src))
    for key, label in (("hs", "X"), ("hsh", "X cap {h=0}"), ("hsa", "sat(X,a) (part off a=0)")):
        print(f"{label}: HP {hp([int(x) for x in v[key].split(',')])}")
    for k in range(1, kmax + 1):
        print(f"I:h^{k}: HP {hp([int(x) for x in v[f'q{k}'].split(',')])}")
    print("affine chart h=1: vdim", v["vdim"], "; first generator", v["affine"][:60], flush=True)


def locate(name, p=32003, k=1):
    if name == "statelimit":       # the X88 referee's profile-free state limit (own_top_1.json)
        data = {"names": ["a", "u", "v", "w", "h"], "G": "0 (state limit)",
                "polys": json.loads((ROOT / "swarm/X88/review/own_top_1.json").read_text())}
        (OUT / "statelimit.json").write_text(json.dumps(data))
    ring, polys, data = load(name)
    names = ring.names()
    print("case", name, "G", data["G"])
    src = [singular.ring(p, names), singular.ideal(polys, names, char=p), 'LIB "primdec.lib";',
           (f"ideal B = std(I); ideal J = std(quotient(B, ideal(h^{k})));" if k > 0 else "ideal B = std(I); ideal J = std(B + ideal(h));"),
           "list L = primdecGTZ(J); int n = size(L); int i; string out = \"\";",
           "for (i = 1; i <= n; i++) { ideal Q = std(L[i][1]); ideal P = std(L[i][2]);"
           " out = out + \"[\" + string(P) + \"] hilbQ=\" + string(hilb(Q,1)) + \" hilbP=\" + string(hilb(P,1)) + \"|\"; }",
           singular.emit("comps", "out"), singular.emit("n", "n")]
    v = run("\n".join(src))
    print(f"components of I:h^{k}:" if k else "components of I + (h):", v["n"])
    for comp in v["comps"].split("|"):
        if not comp:
            continue
        pr, rest = comp.split("] ")
        hq = rest.split(" hilbP=")[0].replace("hilbQ=", "")
        hpp = rest.split(" hilbP=")[1]
        print(" prime", pr[1:], " length(Q):", hp([int(x) for x in hq.split(",")]),
              " deg(P):", hp([int(x) for x in hpp.split(",")]))


if __name__ == "__main__":
    mode, nm = sys.argv[1], sys.argv[2]
    if mode == "gen":
        gen(nm, int(sys.argv[3]) if len(sys.argv) > 3 else 7)
    elif mode == "test":
        test(nm)
    elif mode == "locate":
        locate(nm, k=int(sys.argv[3]) if len(sys.argv) > 3 else 1)
