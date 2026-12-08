"""M166: M163's resonant symmetric Killing data (Theorem G) over F_p, then the local test and the 15 pair cuts.

Symmetric constants (omG = lFG = mFFG = mGGG = 0); a stationary point p on Fix = {d=-c, a=-dl t/2, v=-u, e=0} with
u = -sigma, sigma = dl t + 4c, hF = a^2 + 2 dl t c (D(p) = 0 then needs A = sigma^2 and D_e = 0: hFF, lFF);
resonance (M163 resonant_exact.py): an even vector e+ = E1 + k2 E2 + k3 E3 (E1 = d/dt - dl/2 d/da, E2 = d/dc - d/dd,
E3 = d/du - d/dv) with J_+ e+ = 0 (rank J <= 4) and Lam^2 e+ = mu e+, Lam = dD/dP(p).  t, c random; unknowns dl, omF,
lGG, mFGG, hF, hFF, lFF, u, hFFF, mFFF, hFFFF, k2, k3, mu.  msolve solve mode; F_p-rational solutions.
Usage: swarm/sw run M166 swarm/M166/work/resonant_modp.py SEED [p] [run]
"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
import flint  # noqa: E402
from qslib import msolve  # noqa: E402

UNK = ("dl", "omF", "lGG", "mFGG", "hF", "hFF", "lFF", "u", "hFFF", "mFFF", "hFFFF", "k2", "k3", "mu")


def fixr(f, names, num, p, ctx):
    """restrict to Fix with t, c numeric, a = -dl t/2 with dl a variable, v = -u, e = 0, d = -c."""
    cn = ctx.names()
    t0, c0 = num["t"], num["c"]
    mt2 = (-t0 * L.inv(2, p)) % p
    d = {}
    for ex, co in zip(f.monoms(), f.coeffs()):
        e = dict(zip(names, ex))
        if e["e"]:
            continue
        val = L.res(co, p) * pow(t0, e["t"], p) * pow(c0, e["c"], p) * pow((-c0) % p, e["d"], p) % p
        val = val * pow(mt2, e["a"], p) % p
        if e["v"] % 2:
            val = (-val) % p
        key = [0] * len(cn)
        key[cn.index("u")] = e["u"] + e["v"]
        key[cn.index("dl")] = e["dl"] + e["a"]
        for k in L.CONST:
            if k == "dl" or not e[k]:
                continue
            if k in num:
                val = val * pow(num[k], e[k], p) % p
            else:
                key[cn.index(k)] += e[k]
        if val:
            key = tuple(key)
            d[key] = (d.get(key, 0) + val) % p
    return ctx.from_dict({k: v for k, v in d.items() if v})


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
    one = ctx.from_dict({tuple([0] * len(UNK)): 1})
    for attempt in range(12):
        num = {"omG": 0, "lFG": 0, "mFFG": 0, "mGGG": 0, "t": rnd.randrange(1, p), "c": rnd.randrange(1, p)}
        t0, c0 = num["t"], num["c"]
        dl = g["dl"]
        eqs = [g["hF"] - dl * dl * (t0 * t0 * L.inv(4, p) % p) - dl * (2 * t0 * c0 % p),
               g["u"] + dl * t0 + 4 * c0]
        # the field at p, and Lam = d(num_x)/dy / M_x
        M = {}
        Lam = {}
        for x in L.CHART:
            fnum, sh = S.field[x]
            eqs.append(fixr(fnum, names, num, p, ctx))
            M[x] = pow(t0, sh[0], p) * pow(c0, sh[1], p) * pow((-c0) % p, sh[2], p) % p
            Lam[x] = {y: fixr(fnum.derivative(ci[y]), names, num, p, ctx) * L.inv(M[x], p) for y in L.CHART}
        ep = {"t": one, "c": g["k2"], "d": -g["k2"], "a": dl * ((-L.inv(2, p)) % p), "u": g["k3"], "v": -g["k3"],
              "e": 0 * one}
        Le = {x: sum((Lam[x][y] * ep[y] for y in L.CHART), 0 * one) for x in L.CHART}
        LLe = {x: sum((Lam[x][y] * Le[y] for y in L.CHART), 0 * one) for x in L.CHART}
        for x in L.CHART:
            eqs.append(LLe[x] - g["mu"] * ep[x])
        for k in L.NAMES:
            f = R[k][0]
            eqs.append(fixr(f, names, num, p, ctx))
            dv = {x: fixr(f.derivative(ci[x]), names, num, p, ctx) for x in L.CHART}
            eqs.append(sum((dv[x] * ep[x] for x in L.CHART), 0 * one))
        eqs = [e for e in eqs if e != 0]
        print("attempt %d: %d equations, terms %s, degrees %s; build %.1f s" % (
            attempt, len(eqs), [len(e) for e in eqs], [e.total_degree() for e in eqs], time.time() - t00), flush=True)
        tmp = os.environ.get("TMPDIR", "/tmp")
        path = os.path.join(tmp, "m166_res_%d_%d.ms" % (seed, os.getpid()))
        msolve.write_input(path, eqs, p, UNK, guards=[g["dl"] * g["u"] * g["mu"]])
        r = msolve.run_msolve(path, timeout=int(os.environ.get("TMO", "1200")), mode="solve", param=1,
                              threads=int(os.environ.get("M166_THREADS", "4")),
                              max_rss_gb=float(os.environ.get("M166_MAXGB", "2.8")))
        print(r.summary(), flush=True)
        ans = r.answer
        if os.path.exists(path) and not os.environ.get("KEEP"):
            os.remove(path)
        if not ans.ok:
            print("NOT FINISHED:", ans.reason); sys.exit(3)
        par = ans.parametrization()
        if par is None:
            print("  no solutions / not zero-dimensional", flush=True)
            continue
        orbs = msolve.galois_orbits(par, check=eqs)
        rat = [o for o in orbs if o.degree == 1 and o.coordinates is not None]
        print("  %d solutions (with multiplicity %s); Galois orbit degrees %s; F_p-rational: %d" % (
            par.n_points, par.degree, sorted(o.degree for o in orbs), len(rat)), flush=True)
        if os.environ.get("ALLORBITS"):
            import extls
            cs = tuple(k for k in UNK if k in L.CONST)
            def pfun(val, F, t0=t0, c0=c0):
                a = F.mul(val["dl"], F.c(-t0 * L.inv(2, p)))
                return [F.c(t0), F.c(c0), F.c(-c0), a, val["u"], (-val["u"]) % F.phi, F.zero]
            extls.orbit_tests(orbs, R, names, num, cs, pfun, p, seed=seed, kind="c2",
                              log=lambda s: print(s, flush=True))
            break
        if not rat:
            continue
        sol = {x: int(cf[0]) for x, cf in rat[0].coordinates.items()}
        print("  solution:", sol)
        kap = {k: 0 for k in L.CONST}
        for k in UNK:
            if k in L.CONST:
                kap[k] = sol[k]
        P = {"t": t0, "c": c0, "d": (-c0) % p, "a": (-sol["dl"] * t0 * L.inv(2, p)) % p, "u": sol["u"],
             "v": (-sol["u"]) % p, "e": 0}
        chk = L.check_point(kap, P, p)
        assign = dict(P); assign.update(kap)
        Dp = [L.eval_modp(S.field[x][0], names, assign, p) for x in L.CHART]
        print("KAPPA", " ".join("%s=%d" % (k, kap[k]) for k in L.CONST))
        print("P", " ".join("%s=%d" % (k, P[k]) for k in L.CHART))
        print("  generators at P: %s; D(P) = %s; mu = %d" % (chk, Dp, sol["mu"]), flush=True)
        assert all(x == 0 for x in chk) and all(x == 0 for x in Dp)
        c2 = L.corank2_test(kap, P, p)
        print("LOCAL rank J = %s; two quadrics: common factor %s -> %s" % (
            c2["rank"], c2.get("common_factor"), "dim_P Z = 1" if c2.get("dim1") else "see rank"), flush=True)
        if run:
            res = L.all_pairs(kap, p, seed=seed, tag="res_%d" % seed, log=lambda s: print(s, flush=True))
            bad = [k for k, v in res.items() if v != "UNIT"]
            print("SUMMARY: %s" % ("all 15 cuts UNIT" if not bad else "not unit/unfinished: %s" % bad), flush=True)
        break


if __name__ == "__main__":
    main()
