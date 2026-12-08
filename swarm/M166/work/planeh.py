"""M166: exhaustive test of a whole plane of constants: kappa_low and m fixed, (hFFF, hFFFF) = (z1, z2) free.

A component C of dimension >= 2 of Z(kappa) has two coordinates x, y algebraically independent on it; then every cut
{x = x0, y = y0} meets C, so (z1, z2) of such a kappa lies on the plane curve Gamma(x0, y0) = closure of the image of
Z_{z}(...) cut by {x=x0, y=y0} (eliminate the chart: msolve -e 6).  Three cuts with independent random values:
  jumped kappa in the plane (with x, y independent on C)  ==>  (z1, z2) in Gamma_0 cap Gamma_1 cap Gamma_2.
If (g0, g1, g2) is the unit ideal in F_p[z1, z2] for every pair (x, y), no kappa of the plane is in E_0 (mod p: CLAIM).
Usage: swarm/sw run M166 swarm/M166/work/planeh.py LOWSPEC x y [p] [ncuts] [seed]
  LOWSPEC: comma list name=value (rationals) for the low constants and m (others 0), e.g. "dl=1".
"""
import os
import random
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
import flint  # noqa: E402
from qslib import msolve  # noqa: E402


def main():
    spec = {kv.split("=")[0]: Fraction(kv.split("=")[1]) for kv in sys.argv[1].split(",")}
    x, y = sys.argv[2], sys.argv[3]
    p = int(sys.argv[4]) if len(sys.argv) > 4 else 65521
    ncuts = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    rnd = random.Random(seed * 7919 + L.CHART.index(x) * 31 + L.CHART.index(y))
    kap = {k: L.res(spec.get(k, Fraction(0)), p) for k in L.CONST if k not in ("hFFF", "hFFFF")}
    S, R = L.sym()
    names = S.names
    rest = tuple(n for n in L.CHART if n not in (x, y))
    keep = rest + ("hFFF", "hFFFF")
    gs = []
    t0 = time.time()
    for cut in range(ncuts):
        vals = {x: rnd.randrange(2, p - 1), y: rnd.randrange(2, p - 1)}
        assign = dict(kap); assign.update(vals)
        ctx = flint.nmod_mpoly_ctx.get(keep, ordering=flint.Ordering.degrevlex, modulus=p)
        polys = [L.specialize(R[k][0], names, assign, keep, p, ctx) for k in L.NAMES]
        gd = None
        for n in ("t", "c", "d"):
            if n in rest:
                h = ctx.gens()[keep.index(n)]
                gd = h if gd is None else gd * h
        tmp = os.environ.get("TMPDIR", "/tmp")
        path = os.path.join(tmp, "m166_planeh_%s%s_%d_%d.ms" % (x, y, cut, os.getpid()))
        msolve.write_input(path, polys, p, keep, guards=[gd] if gd is not None else [])
        r = msolve.run_msolve(path, timeout=int(os.environ.get("TMO", "1200")), mode="g2", threads=4, elim=6,
                              elim_drl=2, max_rss_gb=2.8, max_pairs=1000)
        print("cut %d %s: %s" % (cut, vals, r.summary()), flush=True)
        ans = r.answer
        if not os.environ.get("KEEP"):
            for f in (path, path + ".out"):
                if os.path.exists(f):
                    os.remove(f)
        if not ans.ok:
            print("NOT FINISHED:", ans.reason); sys.exit(3)
        if ans.is_unit:
            print("  the cut is empty for every (z1, z2): unit")
            gs.append(None)
            continue
        el = ans.elimination_ideal()
        print("  elimination ideal: %d generators (of %d); degrees/lengths %s" % (len(el), len(ans.basis),
              [len(f) for f in el]), flush=True)
        if not el:
            print("  elimination ideal is zero: the cut maps onto the whole plane (positive-dimensional fibres?)")
        gs.append(el)
    print("elimination done in %.1f s" % (time.time() - t0), flush=True)
    if any(g is None for g in gs):
        print("RESULT plane (%s,%s): some cut empty for all z: no jumped kappa with (%s,%s) independent" % (x, y, x, y))
        return
    # combine in Singular-free way: msolve on the union of the bases in (hFFF, hFFFF)
    ctx2 = flint.nmod_mpoly_ctx.get(("hFFF", "hFFFF"), ordering=flint.Ordering.degrevlex, modulus=p)
    allp = []
    for b in gs:
        for f in b:
            allp.append(f)
    path = os.path.join(os.environ.get("TMPDIR", "/tmp"), "m166_planeh_comb_%d.ms" % os.getpid())
    msolve.write_input(path, allp, p, ("hFFF", "hFFFF"))
    r = msolve.run_msolve(path, timeout=600, mode="g2", threads=4, linalg=2)
    ans = r.answer
    print("combined: %s" % r.summary())
    if not ans.ok:
        print("NOT FINISHED:", ans.reason); sys.exit(3)
    if ans.is_unit:
        print("RESULT plane (%s,%s): UNIT (no kappa of the plane has a 2-dim component with %s,%s independent)" % (x, y, x, y))
    else:
        print("RESULT plane (%s,%s): candidates remain: basis %s, vdim %s" % (x, y, ans.leading_monomials(), ans.vdim()))
        for f in ans.basis[:4]:
            print("   ", str(f)[:300])


if __name__ == "__main__":
    main()
