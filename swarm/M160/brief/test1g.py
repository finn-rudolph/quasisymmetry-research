"""M160 first test, part G: primary decomposition of the velocity boundary (cover ring) of the 9- and 24-row sets
at G = 7/3, mod 32003: components, their radicals and Hilbert numerators (where is the 9-row set's extra length 2?)."""
from collections import defaultdict
import common
from common import SUBSETS
from flint import fmpq, fmpq_mpoly_ctx
from qslib import singular
import lifts as X89lifts
from test1 import sing

bs, fs = X89lifts.sources((1, 3, 5))
R4 = fmpq_mpoly_ctx.get(("a", "u", "v", "w"))
names = ("a", "u", "v", "w")
G = fmpq(7, 3)
for which in ("three", "all"):
    polys = []
    for i in SUBSETS[which]:
        acc = defaultdict(fmpq)
        for (a, u, v, e, g), c in bs[i].terms():
            acc[a, u, v, 2*e] += c*2**int(e)*G**int(g)
        polys.append(R4.from_dict({m: c for m, c in acc.items() if c}))
    src = [singular.ring(32003, names), singular.ideal(polys, names, char=32003), """
LIB "primdec.lib";
list L = primdecGTZ(I);
int k; string out = "";
for (k = 1; k <= size(L); k++) {
  ideal Pk = std(L[k][1]); ideal Rk = std(L[k][2]);
  out = out + "COMP dim " + string(dim(Pk)) + " mult " + string(mult(Pk)) + " radical-mult " + string(mult(Rk))
        + " radical [" + string(Rk) + "] ";
}
""", singular.emit("comps", "out")]
    v = sing("\n".join(src), f"G {which}")
    print(which, flush=True)
    for c in v["comps"].split("COMP")[1:]:
        print("  ", c.strip()[:400], flush=True)
