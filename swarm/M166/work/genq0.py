"""M166: off the theta-fixed families: plant a point P (random, generic) in Z(kappa) with rank J = 5 and q == 0 on ker J,
for non-symmetric constants, mod p; then the local Lyapunov-Schmidt test and the 15 pair cuts.

P and dl, hF, omF, mFFG-free... : P random; the low constants FREE5 = (hFF, omG, lFF, lFG, lGG) and the six high
constants unknown, the rest random.  Unknowns: FREE5, HI (6), ker J = span(k1, k2), k1 = e_t + sum_{i>=3} x_i e_i,
k2 = e_c + sum_{i>=3} y_i e_i (10), left kernel l = (1, l1..l5) (5): 26.  Equations: N(P) = 0, J k1 = J k2 = 0, l J = 0,
q_ij = l.N''(k_i, k_j) = 0.  At numeric P everything is polynomial of low degree in the unknowns.
Usage: swarm/sw run M166 swarm/M166/work/genq0.py SEED [p] [run]
"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
import flint  # noqa: E402
from qslib import msolve  # noqa: E402

FREE5 = tuple(os.environ.get("FREE5", "hFF,omF,lFF,lFG,lGG").split(","))
X = ("x3", "x4", "x5", "x6", "x7", "y3", "y4", "y5", "y6", "y7")
LL = ("l1", "l2", "l3", "l4", "l5")
UNK = FREE5 + X + LL          # the high constants are eliminated: N = B hi + n with B free of FREE5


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
    for attempt in range(5):
        P = {x: rnd.randrange(1, p) for x in L.CHART}
        num = {k: rnd.randrange(1, p) for k in L.LOW if k not in FREE5}
        assign = dict(P); assign.update(num)
        KS = FREE5 + L.HI
        ctxs = flint.nmod_mpoly_ctx.get(KS, ordering=flint.Ordering.degrevlex, modulus=p)
        # B (numeric) and n (polynomial in FREE5): N_i = sum_j B_ij hi_j + n_i
        Bm, nv = [], []
        for k in L.NAMES:
            h = L.specialize(R[k][0], names, assign, KS, p, ctxs)
            row = []
            for j, hn in enumerate(L.HI):
                dh = h.derivative(KS.index(hn))
                assert dh.total_degree() <= 0, "B depends on the free constants"
                row.append(int(dh.coeffs()[0]) if dh != 0 else 0)
            Bm.append(row)
            nv.append(h)
        Binv = flint.nmod_mat(Bm, p).inv()
        pad = (0,) * (len(UNK) - len(FREE5))
        gens_small = ctxs.gens()
        def emb(h0):
            # h0 in ctxs with HI set to 0 already handled by caller
            return ctx.from_dict({tuple(ex[:len(FREE5)]) + pad: int(co) for ex, co in zip(h0.monoms(), h0.coeffs())})
        zero_hi = {}
        n0 = []
        for h in nv:
            d = {}
            for ex, co in zip(h.monoms(), h.coeffs()):
                if any(ex[len(FREE5):]):
                    continue
                d[tuple(ex)] = int(co)
            n0.append(emb(ctxs.from_dict(d)))
        HIV = [sum((n0[i] * ((-int(Binv[j, i])) % p) for i in range(6)), 0 * one) for j in range(6)]
        def sp(f):
            h = L.specialize(f, names, assign, KS, p, ctxs)
            tot = 0 * one
            for ex, co in zip(h.monoms(), h.coeffs()):
                term = ctx.from_dict({tuple(ex[:len(FREE5)]) + pad: int(co)})
                for j in range(6):
                    if ex[len(FREE5) + j]:
                        term *= HIV[j] ** ex[len(FREE5) + j]
                tot += term
            return tot
        k1 = [one, zero] + [g[x] for x in X[:5]]
        k2 = [zero, one] + [g[x] for x in X[5:]]
        lam = [one] + [g[x] for x in LL]
        eqs = []
        Jrows = []
        qs = [zero, zero, zero]
        for n, k in enumerate(L.NAMES):
            f = R[k][0]
            eqs.append(sp(f))
            d1 = [f.derivative(ci[x]) for x in L.CHART]
            row = [sp(h) for h in d1]
            Jrows.append(row)
            H = [[None] * 7 for _ in range(7)]
            for a in range(7):
                for b in range(a, 7):
                    H[a][b] = H[b][a] = sp(d1[a].derivative(ci[L.CHART[b]]))
            def form(u, w):
                tot = zero
                for a in range(7):
                    if u[a] == 0:
                        continue
                    for b in range(7):
                        if w[b] == 0 or H[a][b] == 0:
                            continue
                        tot += u[a] * w[b] * H[a][b]
                return tot
            qs[0] += lam[n] * form(k1, k1)
            qs[1] += lam[n] * form(k1, k2)
            qs[2] += lam[n] * form(k2, k2)
        for row in Jrows:
            for kv in (k1, k2):
                eqs.append(sum((row[a] * kv[a] for a in range(7)), zero))
        for a in range(7):
            eqs.append(sum((lam[n] * Jrows[n][a] for n in range(6)), zero))
        eqs += qs
        eqs = [e for e in eqs if e != 0]
        print("attempt %d: %d equations in %d unknowns; degrees %s; terms %s; build %.1f s" % (
            attempt, len(eqs), len(UNK), [e.total_degree() for e in eqs], [len(e) for e in eqs],
            time.time() - t00), flush=True)
        tmp = os.environ.get("TMPDIR", "/tmp")
        path = os.path.join(tmp, "m166_genq0_%d_%d.ms" % (seed, os.getpid()))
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
        kap = dict(num)
        for k in FREE5:
            kap[k] = sol[k]
        for j, hn in enumerate(L.HI):
            kap[hn] = L._ev(HIV[j], [sol.get(x, 0) for x in UNK], p)
        print("KAPPA", " ".join("%s=%d" % (k, kap[k]) for k in L.CONST))
        print("P", " ".join("%s=%d" % (k, P[k]) for k in L.CHART))
        chk = L.check_point(kap, P, p)
        out = L.local_test(kap, P, p)
        print("  generators at P: %s; rank J = %d; q = %s" % (chk, out["rank"], out.get("q")), flush=True)
        o, seq = L.ls_test(kap, P, p, kmax=6, seed=seed)
        print("LOCAL Lyapunov-Schmidt: first nonzero order %s (l.e_j: %s) -> %s" % (
            o, seq, "dim_P Z = 1" if isinstance(o, int) else "INCONCLUSIVE"), flush=True)
        if run:
            res = L.all_pairs(kap, p, seed=seed, tag="genq0_%d" % seed, log=lambda s: print(s, flush=True))
            bad = [k for k, v in res.items() if v != "UNIT"]
            print("SUMMARY: %s" % ("all 15 cuts UNIT" if not bad else "not unit/unfinished: %s" % bad), flush=True)
        break


if __name__ == "__main__":
    main()
