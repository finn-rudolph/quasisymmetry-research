"""M166: off the theta-fixed families: plant a point P with rank J <= 4 into Z(kappa), non-symmetric constants, mod p;
then the local test (corank2_higher: lowest forms of the two LS functions on the 3-dim kernel) and the 15 pair cuts.

P = (t,c,d,a,u,v) random, eta unknown; dl, hF, omG random; FREE5 = (hFF, omF, lFF, lFG, lGG) unknown; the six high
constants are eliminated linearly (N = B hi + n, B free of eta and FREE5).  Left kernel of J of dim >= 2:
l1 = (1, 0, a3..a6), l2 = (0, 1, b3..b6) with l_i J = 0 (14 equations); unknowns 5 + 1 + 8 = 14.
Usage: swarm/sw run M166 swarm/M166/work/genrank4.py SEED [p] [run]
"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
import flint  # noqa: E402
from qslib import msolve  # noqa: E402

FREE5 = ("hFF", "omF", "lFF", "lFG", "lGG")
FR = FREE5 + ("e",)
LL = ("a3", "a4", "a5", "a6", "b3", "b4", "b5", "b6")
UNK = FR + LL


def main():
    seed = int(sys.argv[1])
    p = int(sys.argv[2]) if len(sys.argv) > 2 else 65521
    run = len(sys.argv) > 3 and sys.argv[3] == "1"
    rnd = random.Random(seed)
    S, R = L.sym()
    names = S.names
    ci = {x: names.index(x) for x in names}
    ctx = flint.nmod_mpoly_ctx.get(UNK, ordering=flint.Ordering.degrevlex, modulus=p)
    g = dict(zip(UNK, ctx.gens()))
    one = ctx.from_dict({tuple([0] * len(UNK)): 1})
    zero = 0 * one
    t00 = time.time()
    KS = FR + L.HI
    ctxs = flint.nmod_mpoly_ctx.get(KS, ordering=flint.Ordering.degrevlex, modulus=p)
    pad = (0,) * (len(UNK) - len(FR))
    for attempt in range(5):
        P = {x: rnd.randrange(1, p) for x in L.CHART if x != "e"}
        num = {k: rnd.randrange(1, p) for k in L.LOW if k not in FREE5}
        assign = dict(P); assign.update(num)
        Bm, n0 = [], []
        for k in L.NAMES:
            h = L.specialize(R[k][0], names, assign, KS, p, ctxs)
            row = []
            for j, hn in enumerate(L.HI):
                dh = h.derivative(KS.index(hn))
                assert dh.total_degree() <= 0, "B depends on the free unknowns"
                row.append(int(dh.coeffs()[0]) if dh != 0 else 0)
            Bm.append(row)
            d = {}
            for ex, co in zip(h.monoms(), h.coeffs()):
                if not any(ex[len(FR):]):
                    d[tuple(ex[:len(FR)]) + pad] = int(co)
            n0.append(ctx.from_dict(d))
        Binv = flint.nmod_mat(Bm, p).inv()
        HIV = [sum((n0[i] * ((-int(Binv[j, i])) % p) for i in range(6)), zero) for j in range(6)]

        def sp(f):
            h = L.specialize(f, names, assign, KS, p, ctxs)
            tot = zero
            for ex, co in zip(h.monoms(), h.coeffs()):
                term = ctx.from_dict({tuple(ex[:len(FR)]) + pad: int(co)})
                for j in range(6):
                    if ex[len(FR) + j]:
                        term *= HIV[j] ** ex[len(FR) + j]
                tot += term
            return tot
        Jrows = []
        for k in L.NAMES:
            f = R[k][0]
            assert sp(f) == 0
            Jrows.append([sp(f.derivative(ci[x])) for x in L.CHART])
        l1 = [one, zero] + [g[x] for x in LL[:4]]
        l2 = [zero, one] + [g[x] for x in LL[4:]]
        eqs = []
        for lam in (l1, l2):
            for a in range(7):
                eqs.append(sum((lam[n] * Jrows[n][a] for n in range(6)), zero))
        eqs = [e for e in eqs if e != 0]
        print("attempt %d: %d equations in %d unknowns; degrees %s; terms %s; build %.1f s" % (
            attempt, len(eqs), len(UNK), [e.total_degree() for e in eqs], [len(e) for e in eqs],
            time.time() - t00), flush=True)
        path = os.path.join(os.environ.get("TMPDIR", "/tmp"), "m166_genr4_%d_%d.ms" % (seed, os.getpid()))
        msolve.write_input(path, eqs, p, UNK)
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
            print("  no solutions / not zero-dimensional (dimension %s)" % ans.dimension, flush=True)
            continue
        orbs = msolve.galois_orbits(par, check=eqs)
        rat = [o for o in orbs if o.degree == 1 and o.coordinates is not None]
        print("  %d solutions (with multiplicity %s); Galois orbit degrees %s; F_p-rational: %d" % (
            par.n_points, par.degree, sorted(o.degree for o in orbs), len(rat)), flush=True)
        if not rat:
            continue
        sol = {x: int(cf[0]) for x, cf in rat[0].coordinates.items()}
        vals = [sol.get(x, 0) for x in UNK]
        kap = dict(num)
        for k in FREE5:
            kap[k] = sol[k]
        for j, hn in enumerate(L.HI):
            kap[hn] = L._ev(HIV[j], vals, p)
        P["e"] = sol["e"]
        print("KAPPA", " ".join("%s=%d" % (k, kap[k]) for k in L.CONST))
        print("P", " ".join("%s=%d" % (k, P[k]) for k in L.CHART))
        print("  generators at P: %s" % L.check_point(kap, P, p), flush=True)
        print("LOCAL", L.corank2_higher(kap, P, p), flush=True)
        if run:
            res = L.all_pairs(kap, p, seed=seed, tag="genr4_%d" % seed, log=lambda s: print(s, flush=True))
            bad = [k for k, v in res.items() if v != "UNIT"]
            print("SUMMARY: %s" % ("all 15 cuts UNIT" if not bad else "not unit/unfinished: %s" % bad), flush=True)
        break


if __name__ == "__main__":
    main()
