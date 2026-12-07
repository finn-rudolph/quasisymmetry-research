"""(K3) for rows 0-8, exact over Q[U,V,E,G]: in the chart a = 1 the top parts (velocity boundary polynomials
b_i(1,U,V,E,G), X89 lifts.sources, the single-unit formula asserted per row) of rows 0-8 generate exactly
(3(U+V)-4G, 2E-(U-V), UV) of M148 BRIEF (K3), eq. (3); also for the order-0 rows 0, 3, 6 alone and for the 24 rows.
On a = 0 the top part of row 0 is 16(us-eta)(eta+vs) t^2 c d (checked) and every b_i vanishes on both conics
(checked by substitution), so the reduced boundary of rows 0-8 is that of the 24 rows at every position and G."""
from common import SUB
from flint import fmpq_mpoly_ctx
from qslib import singular
from lifts import sources

R4 = fmpq_mpoly_ctx.get(("u", "v", "e", "g"))
NAMES = ("u", "v", "e", "g")


def chart_a1(b):
    return b.compose(R4.constant(1), *R4.gens(), ctx=R4)


def check(bs, sub, label):
    polys = [chart_a1(bs[i]) for i in sub]
    u, v, e, g = R4.gens()
    J = [3*(u+v)-4*g, 2*e-(u-v), u*v]
    src = [singular.ring(0, NAMES), singular.ideal(polys, NAMES), singular.ideal(J, NAMES, name="J"), """
ideal SI = std(I); ideal SJ = std(J);
int inJ = (size(reduce(I, SJ, 1)) == 0);
int inI = (size(reduce(J, SI, 1)) == 0);
""", singular.emit("I_in_J", "inJ"), singular.emit("J_in_I", "inI")]
    res = singular.run("\n".join(src), timeout=600, max_rss_gb=1.5, cores="8-11")
    if not res.ok:
        print(label, "SINGULAR FAILED", res.reason, res.error_lines[:5])
        raise SystemExit(3)
    print(label, "rows", list(sub), "chart a=1: ideal of tops in (3):", res.values["I_in_J"],
          "; (3) in ideal of tops:", res.values["J_in_I"], flush=True)
    return res.values["I_in_J"] == "1" and res.values["J_in_I"] == "1"


def conics(bs, sub):
    RG = bs[0].context()
    a, u, v, e, g = RG.gens()
    b0 = bs[0]
    top0 = b0.compose(RG.constant(0), u, v, e, g)
    assert top0 == 16*(u*(u+v)-e)*(e+v*(u+v)), top0
    for i in sub:
        for eta in (u*(u+v), -v*(u+v)):
            assert not bs[i].compose(RG.constant(0), u, v, eta, g), i
    print("a=0: top of row 0 is 16(us-eta)(eta+vs); rows", list(sub), "vanish on both conics", flush=True)


if __name__ == "__main__":
    bs, fs = sources()
    conics(bs, SUB)
    assert check(bs, SUB, "rows 0-8:") and check(bs, range(24), "all 24 (control):")
    # Information only: the three order-0 rows give an ideal inside (3) but not all of it (X89 Sec. 4 uses them only
    # in the completed local ring at q).
    check(bs, (0, 3, 6), "order 0 of 6H03, W12, W21 (information):")
    print("boundary (K3) for rows 0-8: OK", flush=True)
