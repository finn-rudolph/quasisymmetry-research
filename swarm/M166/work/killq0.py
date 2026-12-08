"""M166: symmetric Killing points (S4's first theta-fixed family) where S4's form q vanishes identically:
D(P) = 0 at a theta-fixed P (u = -sigma, hF = a^2 + 2 dl t c), rank J = 5 and q == 0 on ker J.  Then the
Lyapunov-Schmidt test at every point of the fibre (all Galois orbits, extls.py) and, with run = 1, the 15 pair cuts at
an F_p-rational point.  Symmetric constants; t, c, lFF random; unknowns dl, omF, lGG, mFGG, hF, hFF, u, hFFF, mFFF,
hFFFF, x1, y1, x2, y2, l1..l5 (kernel k1 = O1 + x1 O3 + y1 O4, k2 = O2 + x2 O3 + y2 O4; left kernel (1, l1..l5)).
Usage: swarm/sw run M166 swarm/M166/work/killq0.py SEED [p] [run]
"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
import flint  # noqa: E402
from qslib import msolve  # noqa: E402
from resonant_modp import fixr  # noqa: E402
from fixrank4 import fix_restrict  # noqa: E402
import extls  # noqa: E402

CS = ("dl", "omF", "lGG", "mFGG", "hF", "hFF", "hFFF", "mFFF", "hFFFF")
if os.environ.get("DLNUM"):   # dl numeric (lower degrees): hF and u are then numbers; lFF unknown instead
    CS = ("omF", "lGG", "mFGG", "hFF", "lFF", "hFFF", "mFFF", "hFFFF")
AUX = ("x1", "y1", "x2", "y2", "l1", "l2", "l3", "l4", "l5")
UNK = CS + ("u",) + AUX
ODD = {"O1": [("c", 1), ("d", 1)], "O2": [("a", 1)], "O3": [("u", 1), ("v", 1)], "O4": [("e", 1)]}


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
    zero = 0 * one
    for attempt in range(6):
        num = {"omG": 0, "lFG": 0, "mFFG": 0, "mGGG": 0, "t": rnd.randrange(1, p), "c": rnd.randrange(1, p),
               "lFF": rnd.randrange(1, p)}
        t0, c0 = num["t"], num["c"]
        if os.environ.get("DLNUM"):
            del num["lFF"]
            num["dl"] = rnd.randrange(1, p)
            a0 = (-num["dl"] * t0 * L.inv(2, p)) % p
            num["hF"] = (a0 * a0 + 2 * num["dl"] * t0 * c0) % p
            fx = fix_restrict
            eqs = [g["u"] + (num["dl"] * t0 + 4 * c0) % p]
        else:
            fx = fixr
            dl = g["dl"]
            eqs = [g["hF"] - dl * dl * (t0 * t0 * L.inv(4, p) % p) - dl * (2 * t0 * c0 % p),
                   g["u"] + dl * t0 + 4 * c0]
        for x in L.CHART:
            eqs.append(fx(S.field[x][0], names, num, p, ctx))
        k1 = {"O1": one, "O2": zero, "O3": g["x1"], "O4": g["y1"]}
        k2 = {"O1": zero, "O2": one, "O3": g["x2"], "O4": g["y2"]}
        lam = [one] + [g["l%d" % i] for i in range(1, 6)]
        Jrows, Hq = [], [zero, zero, zero]
        for n, k in enumerate(L.NAMES):
            f = R[k][0]
            eqs.append(fx(f, names, num, p, ctx))
            d1 = {x: f.derivative(ci[x]) for x in L.CHART}
            r1 = {x: fx(d1[x], names, num, p, ctx) for x in L.CHART}
            Jrows.append(r1)
            H = {}
            for A in ODD:
                for B in ODD:
                    if (B, A) in H:
                        H[(A, B)] = H[(B, A)]
                    else:
                        H[(A, B)] = sum((fx(d1[xa].derivative(ci[xb]), names, num, p, ctx)
                                         for xa, _ in ODD[A] for xb, _ in ODD[B]), zero)
            def form(ka, kb):
                return sum((ka[A] * kb[B] * H[(A, B)] for A in ODD for B in ODD if ka[A] != 0 and kb[B] != 0), zero)
            Hq[0] += lam[n] * form(k1, k1)
            Hq[1] += lam[n] * form(k1, k2)
            Hq[2] += lam[n] * form(k2, k2)
        for r1 in Jrows:
            for kv in (k1, k2):
                eqs.append(sum((kv[A] * r1[x] for A, lst in ODD.items() if kv[A] != 0 for x, _ in lst), zero))
        for x in L.CHART:
            eqs.append(sum((lam[n] * Jrows[n][x] for n in range(6)), zero))
        eqs += Hq
        eqs = [e for e in eqs if e != 0]
        print("attempt %d: %d equations in %d unknowns, degrees %s; build %.1f s" % (
            attempt, len(eqs), len(UNK), [e.total_degree() for e in eqs], time.time() - t00), flush=True)
        path = os.path.join(os.environ.get("TMPDIR", "/tmp"), "m166_killq0_%d_%d.ms" % (seed, os.getpid()))
        msolve.write_input(path, eqs, p, UNK, guards=[g["u"]] if os.environ.get("DLNUM") else [g["dl"] * g["u"]])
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
            print("  no solutions or not zero-dimensional (dimension %s)" % getattr(ans, "dimension", "?"), flush=True)
            continue
        orbs = msolve.galois_orbits(par, check=eqs)
        rat = [o for o in orbs if o.degree == 1 and o.coordinates is not None]
        print("  %d solutions; Galois orbit degrees %s; F_p-rational: %d" % (
            par.n_points, sorted(o.degree for o in orbs), len(rat)), flush=True)
        def pfun(val, F, t0=t0, c0=c0, num=num):
            a = F.mul(val["dl"] if "dl" in val else F.c(num["dl"]), F.c(-t0 * L.inv(2, p)))
            return [F.c(t0), F.c(c0), F.c(-c0), a, val["u"], (-val["u"]) % F.phi, F.zero]
        extls.orbit_tests(orbs, R, names, num, CS, pfun, p, seed=seed, kind="ls", log=lambda s: print(s, flush=True))
        if rat:
            sol = {x: int(cf[0]) for x, cf in rat[0].coordinates.items()}
            kap = {k: num[k] for k in L.CONST if k in num}
            for k in CS:
                kap[k] = sol[k]
            dlv = sol["dl"] if "dl" in sol else num["dl"]
            P = {"t": t0, "c": c0, "d": (-c0) % p, "a": (-dlv * t0 * L.inv(2, p)) % p, "u": sol["u"],
                 "v": (-sol["u"]) % p, "e": 0}
            assign = dict(P); assign.update(kap)
            Dp = [L.eval_modp(S.field[x][0], names, assign, p) for x in L.CHART]
            print("KAPPA", " ".join("%s=%d" % (k, kap[k]) for k in L.CONST))
            print("P", " ".join("%s=%d" % (k, P[k]) for k in L.CHART))
            print("  generators at P: %s; D(P) = %s" % (L.check_point(kap, P, p), Dp), flush=True)
            if run:
                res = L.all_pairs(kap, p, seed=seed, tag="killq0_%d" % seed, log=lambda s: print(s, flush=True))
                bad = [k for k, v in res.items() if v != "UNIT"]
                print("SUMMARY: %s" % ("all 15 cuts UNIT" if not bad else "not unit/unfinished: %s" % bad), flush=True)
        break


if __name__ == "__main__":
    main()
