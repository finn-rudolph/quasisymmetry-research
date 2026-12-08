"""M166: plant a theta-fixed point where rank J = 5 and the second-order form q vanishes identically on ker J
(the stratum where S4's Appendix test is inconclusive) into Z(kappa) mod p, symmetric constants; then the 15 pair cuts.

Fix = {d=-c, a=-dl t/2, v=-u, e=0}; odd directions O1 = d/dc + d/dd, O2 = d/da, O3 = d/du + d/dv, O4 = d/de.
ker J = span(k1, k2), k1 = O1 + x1 O3 + y1 O4, k2 = O2 + x2 O3 + y2 O4 (J_- k = 0); left kernel l = (1, l1..l5)
(l J = 0); q_ij = sum_n l_n N_n''(k_i, k_j) = 0.  Unknowns: u, lGG, lFF, hFFF, mFFF, mFGG, hFFFF, x1, y1, x2, y2,
l1..l5 (16); t, c and the other low constants random.  msolve solve mode over F_p; F_p-rational solutions.
Usage: swarm/sw run M166 swarm/M166/work/fixq0.py SEED [p] [run]
"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
from fixrank4 import fix_restrict  # noqa: E402
import flint  # noqa: E402
from qslib import msolve  # noqa: E402

FREE = ("lGG", "lFF")
HI4 = ("hFFF", "mFFF", "mFGG", "hFFFF")
AUX = ("x1", "y1", "x2", "y2", "l1", "l2", "l3", "l4", "l5")
UNK = ("u",) + FREE + HI4 + AUX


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
    ODD = {"O1": [("c", 1), ("d", 1)], "O2": [("a", 1)], "O3": [("u", 1), ("v", 1)], "O4": [("e", 1)]}
    for attempt in range(10):
        num = {k: rnd.randrange(1, p) for k in L.LOW if k not in FREE}
        for k in ("omG", "lFG"):
            num[k] = 0
        num["mFFG"] = 0; num["mGGG"] = 0
        num["t"] = rnd.randrange(1, p); num["c"] = rnd.randrange(1, p)
        dl = num["dl"]
        h2 = dl * L.inv(2, p) % p
        k1 = {"O1": one, "O2": 0 * one, "O3": g["x1"], "O4": g["y1"]}
        k2 = {"O1": 0 * one, "O2": one, "O3": g["x2"], "O4": g["y2"]}
        lam = [one] + [g["l%d" % i] for i in range(1, 6)]
        gens, Jrows, Hq = [], [], [0 * one, 0 * one, 0 * one]
        for n, k in enumerate(L.NAMES):
            f = R[k][0]
            gens.append(fix_restrict(f, names, num, p, ctx))
            d1 = {x: f.derivative(ci[x]) for x in L.CHART}
            r1 = {x: fix_restrict(d1[x], names, num, p, ctx) for x in L.CHART}
            Jrows.append(r1)
            # directional second derivatives along odd directions
            def dd(A, B):
                tot = 0 * one
                for xa, ca in ODD[A]:
                    for xb, cb in ODD[B]:
                        tot += fix_restrict(d1[xa].derivative(ci[xb]), names, num, p, ctx)
                return tot
            H = {}
            for A in ODD:
                for B in ODD:
                    if (B, A) in H:
                        H[(A, B)] = H[(B, A)]
                    else:
                        H[(A, B)] = dd(A, B)
            def form(ka, kb):
                tot = 0 * one
                for A in ODD:
                    for B in ODD:
                        if ka[A] != 0 and kb[B] != 0:
                            tot += ka[A] * kb[B] * H[(A, B)]
                return tot
            Hq[0] += lam[n] * form(k1, k1)
            Hq[1] += lam[n] * form(k1, k2)
            Hq[2] += lam[n] * form(k2, k2)
        eqs = [e for e in gens if e != 0]
        # J k = 0 for k1, k2 (odd directions)
        def Jdir(r1, kv):
            tot = 0 * one
            for A, lst in ODD.items():
                if kv[A] != 0:
                    for x, cf in lst:
                        tot += kv[A] * r1[x]
            return tot
        for r1 in Jrows:
            for kv in (k1, k2):
                e = Jdir(r1, kv)
                if e != 0:
                    eqs.append(e)
        # l J = 0 (seven chart directions; restricted to Fix the chart derivative along v is d/dv etc.)
        for x in L.CHART:
            e = sum((lam[n] * Jrows[n][x] for n in range(6)), 0 * one)
            if e != 0:
                eqs.append(e)
        eqs += [h for h in Hq if h != 0]
        print("attempt %d: %d equations, terms %s, degrees %s; build %.1f s" % (
            attempt, len(eqs), [len(e) for e in eqs], [e.total_degree() for e in eqs], time.time() - t00), flush=True)
        tmp = os.environ.get("TMPDIR", "/tmp")
        path = os.path.join(tmp, "m166_fixq0_%d_%d.ms" % (seed, os.getpid()))
        msolve.write_input(path, eqs, p, UNK, guards=[g["u"]])
        r = msolve.run_msolve(path, timeout=int(os.environ.get("TMO", "1500")), mode="solve", param=1, threads=int(os.environ.get("M166_THREADS", "4")),
                              max_rss_gb=2.8)
        print(r.summary(), flush=True)
        ans = r.answer
        if os.path.exists(path) and not os.environ.get("KEEP"):
            os.remove(path)
        if not ans.ok:
            print("NOT FINISHED:", ans.reason); sys.exit(3)
        par = ans.parametrization()
        if par is None:
            print("  no solutions or not zero-dimensional:", ans.reason if hasattr(ans, "reason") else "", flush=True)
            continue
        orbs = msolve.galois_orbits(par, check=eqs)
        rat = [o for o in orbs if o.degree == 1 and o.coordinates is not None]
        print("  %d solutions (with multiplicity %s); Galois orbit degrees %s; F_p-rational: %d" % (
            par.n_points, par.degree, sorted(o.degree for o in orbs), len(rat)), flush=True)
        if os.environ.get("ALLORBITS"):
            # the Lyapunov-Schmidt test at one point of EVERY Galois orbit (all points of the fibre), extls.py
            import extls
            prep = extls.prepare(R, names, num, FREE + HI4, p)
            for o in sorted(orbs, key=lambda o: o.degree):
                if o.coordinates is None:
                    print("ORBIT degree %d: denominator vanishes, skipped" % o.degree, flush=True)
                    continue
                phi = flint.nmod_poly(list(o.factor), p)
                F = extls.Fld(phi, p)
                val = {x: flint.nmod_poly(cf, p) % phi for x, cf in o.coordinates.items()}
                t1 = time.time()
                gens = extls.coeffs_at(F, prep, [val[k] for k in FREE + HI4])
                Pv = [F.c(num["t"]), F.c(num["c"]), F.c(-num["c"]), F.c(-dl * num["t"] * L.inv(2, p)),
                      val["u"], (-val["u"]) % phi, F.zero]
                rk, order, seq = extls.ls_ext(F, gens, Pv, kmax=int(os.environ.get("KMAX", "4")), seed=seed)
                print("ORBIT degree %d: rank J = %d; Lyapunov-Schmidt first nonzero order %s (zero/nonzero by order "
                      "from 2: %s) -> %s  [%.1f s]" % (o.degree, rk, order, seq,
                      "dim_P Z = 1" if order else "INCONCLUSIVE", time.time() - t1), flush=True)
            print("ALLORBITS done", flush=True)
            break
        if not rat:
            continue
        o = rat[0]
        sol = {x: int(cf[0]) for x, cf in o.coordinates.items()}
        print("  solution:", sol)
        kap = {k: num[k] for k in L.CONST if k in num}
        for k in FREE + HI4:
            kap[k] = sol[k]
        P = {"t": num["t"], "c": num["c"], "d": (-num["c"]) % p, "a": (-dl * num["t"] * L.inv(2, p)) % p,
             "u": sol["u"], "v": (-sol["u"]) % p, "e": 0}
        chk = L.check_point(kap, P, p)
        assign = dict(P); assign.update(kap)
        J = [[L.eval_modp(R[k][0].derivative(ci[x]), names, assign, p) for x in L.CHART] for k in L.NAMES]
        rk = flint.nmod_mat(J, p).rank()
        print("KAPPA", " ".join("%s=%d" % (k, kap[k]) for k in L.CONST))
        print("P", " ".join("%s=%d" % (k, P[k]) for k in L.CHART))
        print("  generators at P: %s; rank J = %d" % (chk, rk), flush=True)
        assert all(x == 0 for x in chk)
        if run:
            res = L.all_pairs(kap, p, seed=seed, tag="fixq0_%d" % seed, log=lambda s: print(s, flush=True))
            bad = [k for k, v in res.items() if v != "UNIT"]
            print("SUMMARY: %s" % ("all 15 cuts UNIT" if not bad else "not unit/unfinished: %s" % bad), flush=True)
        break


if __name__ == "__main__":
    main()
