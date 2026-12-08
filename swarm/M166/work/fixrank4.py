"""M166: plant a point of the theta-fixed locus with rank J <= 4 (the even block J_+ of rank <= 2) into Z(kappa) mod p,
for symmetric constants (omG = lFG = mFFG = mGGG = 0), then run the 15 pair cuts of Z(kappa).

On Fix = {d=-c, a=-dl t/2, v=-u, e=0} (coordinates t, c, u) the generators restrict to 4 independent functions; the
Jacobian splits into J_+ (even generators x the 3 directions of Fix) and J_- (odd x 4 odd directions); rank J =
rank J_+ + rank J_- <= 3 + 2. Rank J_+ <= 2 is two conditions. Unknowns: u, lGG, the four high constants
hFFF, mFFF, mFGG, hFFFF, and a kernel vector k = E1 + k2 E2 + k3 E3 of J_+ (E1 = d/dt - dl/2 d/da, E2 = d/dc - d/dd,
E3 = d/du - d/dv); t, c and the other low constants random. msolve solve mode over F_p; F_p-rational solutions.
Usage: swarm/sw run M166 swarm/M166/work/fixrank4.py SEED [p] [run] [nmax]
"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
import flint  # noqa: E402
from qslib import msolve  # noqa: E402

UNK = ("u", "lGG", "hFFF", "mFFF", "mFGG", "hFFFF", "k2", "k3")
UNK_K = ("lGG", "mFGG", "hFF", "lFF", "hFFF", "mFFF", "hFFFF", "k2", "k3", "u")   # Killing mode (u fixed below)


def fix_restrict(f, names, num, p, ctx):
    """restrict f (fmpq_mpoly over chart+consts) to Fix with t, c, dl and the constants in `num` numeric;
    unknowns u and the constants not in num, as variables of ctx (whose names include them)."""
    cn = ctx.names()
    d = {}
    t0, c0, dl = num["t"], num["c"], num["dl"]
    a0 = (-dl * t0 * L.inv(2, p)) % p
    for ex, co in zip(f.monoms(), f.coeffs()):
        e = dict(zip(names, ex))
        if e["e"]:
            continue
        val = L.res(co, p)
        val = val * pow(t0, e["t"], p) * pow(c0, e["c"], p) * pow((-c0) % p, e["d"], p) * pow(a0, e["a"], p) % p
        if e["v"] % 2:
            val = (-val) % p
        key = [0] * len(cn)
        key[cn.index("u")] = e["u"] + e["v"]
        for k in L.CONST:
            if e[k]:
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
    nmax = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    killing = os.environ.get("KILLING") == "1"
    global UNK
    if killing:
        UNK = UNK_K
    rnd = random.Random(seed)
    t00 = time.time()
    S, R = L.sym()
    names = S.names
    ci = {x: names.index(x) for x in names}
    ctx = flint.nmod_mpoly_ctx.get(UNK, ordering=flint.Ordering.degrevlex, modulus=p)
    g = dict(zip(UNK, ctx.gens()))
    for attempt in range(20):
        num = {k: rnd.randrange(1, p) for k in L.LOW if k not in UNK}
        for k in ("omG", "lFG"):
            num[k] = 0
        num["mFFG"] = 0; num["mGGG"] = 0
        num["t"] = rnd.randrange(1, p); num["c"] = rnd.randrange(1, p)
        dl = num["dl"]
        eqs = []
        if killing:
            # symmetric Killing point: a = -dl t/2 (on Fix), hF = a^2 + 2 dl t c, u = -sigma, sigma = dl t + 4c
            a0 = (-dl * num["t"] * L.inv(2, p)) % p
            num["hF"] = (a0 * a0 + 2 * dl * num["t"] * num["c"]) % p
            sig = (dl * num["t"] + 4 * num["c"]) % p
            for xx in ("u", "e"):
                fx = S.field[xx]
                fz = fix_restrict(fx[0], names, num, p, ctx)
                if fz != 0:
                    eqs.append(fz)
            eqs.append(g["u"] + sig)
        for k in L.NAMES:
            f = R[k][0]
            eqs.append(fix_restrict(f, names, num, p, ctx))
            dt, da, dc, dd, du, dv = [f.derivative(ci[x]) for x in ("t", "a", "c", "d", "u", "v")]
            E1 = fix_restrict(dt, names, num, p, ctx) - fix_restrict(da, names, num, p, ctx) * (dl * L.inv(2, p) % p)
            E2 = fix_restrict(dc, names, num, p, ctx) - fix_restrict(dd, names, num, p, ctx)
            E3 = fix_restrict(du, names, num, p, ctx) - fix_restrict(dv, names, num, p, ctx)
            eqs.append(E1 + g["k2"] * E2 + g["k3"] * E3)
        eqs = [e for e in eqs if e != 0]
        print("attempt %d: %d equations, terms %s, degrees %s; build %.1f s" % (
            attempt, len(eqs), [len(e) for e in eqs], [e.total_degree() for e in eqs], time.time() - t00), flush=True)
        tmp = os.environ.get("TMPDIR", "/tmp")
        path = os.path.join(tmp, "m166_fixr4_%d_%d.ms" % (seed, os.getpid()))
        msolve.write_input(path, eqs, p, UNK, guards=[g["u"]])
        r = msolve.run_msolve(path, timeout=900, mode="solve", param=1, threads=int(os.environ.get("M166_THREADS", "4")), max_rss_gb=float(os.environ.get("M166_MAXGB", "2.8")))
        print(r.summary(), flush=True)
        ans = r.answer
        if not ans.ok:
            print("NOT FINISHED:", ans.reason); sys.exit(3)
        par = ans.parametrization()
        if par is None:
            print("  no solutions / not zero-dimensional; next attempt"); continue
        varsx = list(UNK) + ["zg0"]
        orbs = msolve.galois_orbits(par, check=eqs)
        rat = [o for o in orbs if o.degree == 1 and o.coordinates is not None]
        print("  %d solutions (with multiplicity %s); Galois orbit degrees %s; F_p-rational: %d" % (
            par.n_points, par.degree, sorted(o.degree for o in orbs), len(rat)), flush=True)
        if os.path.exists(path):
            os.remove(path)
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
        done = 0
        for o in rat:
            sol = {}
            for x, cf in o.coordinates.items():
                sol[x] = int(cf[0]) if isinstance(cf, (list, tuple)) else int(cf)
            print("  solution:", sol)
            kap = {k: num[k] for k in L.CONST if k in num}
            for k in UNK:
                if k in L.CONST:
                    kap[k] = sol[k]
            P = {"t": num["t"], "c": num["c"], "d": (-num["c"]) % p, "a": (-dl * num["t"] * L.inv(2, p)) % p,
                 "u": sol["u"], "v": (-sol["u"]) % p, "e": 0}
            chk = L.check_point(kap, P, p)
            # rank of the full Jacobian at P
            assign = dict(P); assign.update(kap)
            J = [[L.eval_modp(R[k][0].derivative(ci[x]), names, assign, p) for x in L.CHART] for k in L.NAMES]
            rk = flint.nmod_mat(J, p).rank()
            print("KAPPA", " ".join("%s=%d" % (k, kap[k]) for k in L.CONST))
            print("P", " ".join("%s=%d" % (k, P[k]) for k in L.CHART))
            print("  generators at P: %s; rank J = %d" % (chk, rk), flush=True)
            assert all(x == 0 for x in chk)
            if run:
                res = L.all_pairs(kap, p, seed=seed, tag="fixr4_%d" % seed, log=lambda s: print(s, flush=True))
                bad = [k for k, v in res.items() if v != "UNIT"]
                print("SUMMARY: %s" % ("all 15 cuts UNIT" if not bad else "not unit/unfinished: %s" % bad), flush=True)
            done += 1
            if done >= nmax:
                break
        break


if __name__ == "__main__":
    main()
