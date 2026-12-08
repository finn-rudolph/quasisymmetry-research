"""M166: the second component of the rank-4 locus on Fix(theta): the odd block J_- (2 x 4) of rank 1 (three
conditions; the other component, J_+ of rank 2, is fixrank4.py).  Symmetric constants; Fix = {d=-c, a=-dl t/2,
v=-u, e=0}; odd directions O1 = d/dc + d/dd, O2 = d/da, O3 = d/du + d/dv, O4 = d/de; ker J_- >= 3:
k_i = O_i + x_i O4 (i = 1, 2, 3), J k_i = 0.  Unknowns u, lGG, lFF, hFFF, mFFF, mFGG, hFFFF, x1, x2, x3; t, c and
the other low constants random.  Then the local test (corank2_higher) and, with run = 1, the 15 pair cuts.
Usage: swarm/sw run M166 swarm/M166/work/fixoddr4.py SEED [p] [run]"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
from fixrank4 import fix_restrict  # noqa: E402
import flint  # noqa: E402
from qslib import msolve  # noqa: E402

UNK = ("u", "lGG", "lFF", "hFFF", "mFFF", "mFGG", "hFFFF", "x1", "x2", "x3")
if os.environ.get("RANK3") == "1":     # rank J <= 3 on Fix: rank J_- <= 1 AND rank J_+ <= 2 (kernel E1 + k2 E2 + k3 E3)
    UNK = ("u", "lGG", "lFF", "hFFF", "mFFF", "mFGG", "hFFFF", "hFF", "omF", "x1", "x2", "x3", "k2", "k3")
if os.environ.get("KILLING") == "1":   # symmetric Killing points (D(P) = 0, u = -sigma, hF = a^2 + 2 dl t c)
    UNK = ("u", "lGG", "lFF", "hFFF", "mFFF", "mFGG", "hFFFF", "hFF", "omF", "x1", "x2", "x3")


def main():
    seed = int(sys.argv[1])
    p = int(sys.argv[2]) if len(sys.argv) > 2 else 65521
    run = len(sys.argv) > 3 and sys.argv[3] == "1"
    rnd = random.Random(seed)
    t00 = time.time()
    S, R = L.sym()
    names = S.names
    ci = {x: names.index(x) for x in names}
    ctx = flint.nmod_mpoly_ctx.get(UNK, ordering=flint.Ordering.degrevlex, modulus=p)
    g = dict(zip(UNK, ctx.gens()))
    for attempt in range(10):
        num = {k: rnd.randrange(1, p) for k in L.LOW if k not in UNK}
        for k in ("omG", "lFG"):
            num[k] = 0
        num["mFFG"] = 0; num["mGGG"] = 0
        num["t"] = rnd.randrange(1, p); num["c"] = rnd.randrange(1, p)
        dl = num["dl"]
        eqs = []
        if os.environ.get("KILLING") == "1":
            a0 = (-dl * num["t"] * L.inv(2, p)) % p
            num["hF"] = (a0 * a0 + 2 * dl * num["t"] * num["c"]) % p
            for xx in L.CHART:
                eqs.append(fix_restrict(S.field[xx][0], names, num, p, ctx))
            eqs.append(g["u"] + (dl * num["t"] + 4 * num["c"]) % p)
        for k in L.NAMES:
            f = R[k][0]
            eqs.append(fix_restrict(f, names, num, p, ctx))
            d = {x: fix_restrict(f.derivative(ci[x]), names, num, p, ctx) for x in L.CHART}
            O = [d["c"] + d["d"], d["a"], d["u"] + d["v"]]
            for i in range(3):
                eqs.append(O[i] + g["x%d" % (i + 1)] * d["e"])
            if os.environ.get("RANK3") == "1":
                eqs.append(d["t"] - d["a"] * (dl * L.inv(2, p) % p) + g["k2"] * (d["c"] - d["d"]) + g["k3"] * (d["u"] - d["v"]))
        eqs = [e for e in eqs if e != 0]
        print("attempt %d: %d equations, degrees %s; build %.1f s" % (attempt, len(eqs),
              [e.total_degree() for e in eqs], time.time() - t00), flush=True)
        path = os.path.join(os.environ.get("TMPDIR", "/tmp"), "m166_fixodd_%d_%d.ms" % (seed, os.getpid()))
        msolve.write_input(path, eqs, p, UNK, guards=[g["u"]])
        r = msolve.run_msolve(path, timeout=900, mode="solve", param=1,
                              threads=int(os.environ.get("M166_THREADS", "4")),
                              max_rss_gb=float(os.environ.get("M166_MAXGB", "2.8")))
        print(r.summary(), flush=True)
        ans = r.answer
        if os.path.exists(path):
            os.remove(path)
        if not ans.ok:
            print("NOT FINISHED:", ans.reason); sys.exit(3)
        par = ans.parametrization()
        if par is None:
            print("  no solutions or not zero-dimensional (dimension %s)" % ans.dimension, flush=True)
            continue
        orbs = msolve.galois_orbits(par, check=eqs)
        rat = [o for o in orbs if o.degree == 1 and o.coordinates is not None]
        print("  %d solutions; Galois orbit degrees %s; F_p-rational: %d" % (
            par.n_points, sorted(o.degree for o in orbs), len(rat)), flush=True)
        if os.environ.get("ALLORBITS"):
            import extls
            cs = tuple(k for k in UNK if k in L.CONST)
            def pfun(val, F, num=num, dl=dl):
                return [F.c(num["t"]), F.c(num["c"]), F.c(-num["c"]), F.c(-dl * num["t"] * L.inv(2, p)),
                        val["u"], (-val["u"]) % F.phi, F.zero]
            extls.orbit_tests(orbs, R, names, num, cs, pfun, p, seed=seed, kind="c2",
                              log=lambda s: print(s, flush=True))
            break
        if not rat:
            continue
        sol = {x: int(cf[0]) for x, cf in rat[0].coordinates.items()}
        kap = {k: num[k] for k in L.CONST if k in num}
        for k in UNK:
            if k in L.CONST:
                kap[k] = sol[k]
        P = {"t": num["t"], "c": num["c"], "d": (-num["c"]) % p, "a": (-dl * num["t"] * L.inv(2, p)) % p,
             "u": sol["u"], "v": (-sol["u"]) % p, "e": 0}
        print("KAPPA", " ".join("%s=%d" % (k, kap[k]) for k in L.CONST))
        print("P", " ".join("%s=%d" % (k, P[k]) for k in L.CHART))
        print("  generators at P: %s" % L.check_point(kap, P, p), flush=True)
        if os.environ.get("KILLING") == "1":
            assign = dict(P); assign.update(kap)
            print("  D(P) = %s" % [L.eval_modp(S.field[x][0], names, assign, p) for x in L.CHART], flush=True)
        out = L.corank2_higher(kap, P, p)
        print("LOCAL", out, flush=True)
        if run:
            res = L.all_pairs(kap, p, seed=seed, tag="fixodd_%d" % seed, log=lambda s: print(s, flush=True))
            bad = [k for k, v in res.items() if v != "UNIT"]
            print("SUMMARY: %s" % ("all 15 cuts UNIT" if not bad else "not unit/unfinished: %s" % bad), flush=True)
        break


if __name__ == "__main__":
    main()
