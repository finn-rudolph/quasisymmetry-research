#!/usr/bin/env python3
"""M157 referee, item 1: the raw W11 (and C3, Da) at a type-(iii) pole, with formal jets, in my own engine fj.py,
directly from res_L45.json (W11) and X64's C3.txt.  Also checks that every coefficient below the reported lowest order
vanishes identically WITH the jets as independent symbols (so the lowest coefficient is a necessary condition for
every Puiseux tail, not only integral ones), and that the lowest coefficient is jet-free."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fj  # noqa: E402
from flint import fmpq_mpoly_ctx, fmpq  # noqa: E402

LN = ["x0", "l0", "w0"] + fj.CONSTS
lctx = fmpq_mpoly_ctx.get(tuple(LN), "degrevlex")
lg = dict(zip(LN, lctx.gens()))
half = fmpq(1, 2)


def to_leading(f):
    """polynomial in fj ring (p-free) -> leading values x0,l0,w0 (jets 0); asserts no iG/iH, no p"""
    deg = f.degrees()
    assert deg[fj.IDX["iG"]] == 0 and deg[fj.IDX["iH"]] == 0 and deg[fj.IDX["p"]] == 0
    sub = []
    for n in fj.NAMES:
        if n == "X0":
            sub.append(lg["x0"])
        elif n == "G0":
            sub.append((lg["x0"] - half * lg["l0"] + lg["w0"]) * half)
        elif n == "H0":
            sub.append((lg["x0"] - half * lg["l0"] - lg["w0"]) * half)
        elif n in fj.CONSTS:
            sub.append(lg[n])
        else:
            sub.append(lctx.constant(0))
    return f.compose(*sub, ctx=lctx)


def fac(f):
    if f == 0:
        return "0"
    co, fs = f.factor()
    return f"{co} * " + " * ".join(f"({h})^{e}" for h, e in fs)


def report(name, q, nshow=2):
    co = fj.by_p(q)
    orders = sorted(co)
    low = orders[0]
    print(f"{name}: nominal (formal-jet) lowest order p^{low}; orders present {orders[:4]}...")
    for k in orders[:nshow]:
        f = co[k]
        print(f"   p^{k}: jet-free = {fj.jets_free(f)}; at jets = 0: {fac(to_leading(fj.at_leading(f)))}")
    return low, co


def main():
    t0 = time.time()
    W = fj.eval_frame(fj.res_row("L4_W11"), fj.FRAME)
    C3 = fj.eval_frame(fj.c3_row(), fj.FRAME)
    Da = fj.D(fj.a) - (fj.S(fj.g["hF"]) - fj.a * fj.a - fj.t * fj.c * (2 * fj.dl))
    print(f"evaluated in {time.time()-t0:.1f}s")
    lw, cw = report("W11 raw (I=1, uncleared)", W)
    lc, cc = report("C3 raw", C3)
    ld, cd = report("Da", Da)
    # the type-(iii) leading relations
    x0, l0, w0, omF = lg["x0"], lg["l0"], lg["w0"], lg["omF"]
    da = to_leading(fj.at_leading(cd[ld]))
    print("Da lowest:", fac(da))
    rel = {"l0": -2 * x0}
    c3 = to_leading(fj.at_leading(cc[lc]))
    c3r = c3.compose(*[rel.get(n, lg[n]) for n in LN])
    print("C3 lowest at l0 = -2 x0:", fac(c3r))
    w11 = to_leading(fj.at_leading(cw[lw]))
    w11r = w11.compose(*[rel.get(n, lg[n]) for n in LN])
    print("W11 lowest at l0 = -2 x0:", fac(w11r))
    omsol = 10 * w0 ** 2 - 40 * x0 ** 2
    rel2 = {"l0": -2 * x0, "omF": omsol}
    print("C3 lowest at l0=-2x0, omF = 10w0^2-40x0^2:", fac(c3.compose(*[rel2.get(n, lg[n]) for n in LN])))
    w11rr = w11.compose(*[rel2.get(n, lg[n]) for n in LN])
    print("W11 lowest at l0=-2x0, omF=10w0^2-40x0^2:", fac(w11rr))
    # X73's form: 2 X0^4 W0 (29 T + 16 S - 64) with T = 1/X0^2, S = W0^2/X0^2  ==  2 x0^2 w0 (29 + 16 w0^2 - 64 x0^2)
    x73 = 2 * x0 ** 2 * w0 * (29 + 16 * w0 ** 2 - 64 * x0 ** 2)
    print("W11 lowest - 2 x0^2 w0 (29 + 16 w0^2 - 64 x0^2) =", w11rr - x73)
    for sgn in (1, -1):
        s4 = {"l0": -2 * x0, "omF": lctx.constant(0), "w0": sgn * 2 * x0}
        print(f"W11 lowest at S = 4 (w0 = {sgn}*2x0, l0 = -2x0, omF = 0):", w11.compose(*[s4.get(n, lg[n]) for n in LN]))
    print(f"total {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
