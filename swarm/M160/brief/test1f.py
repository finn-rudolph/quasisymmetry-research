"""M160 first test, part F: where is the extra boundary length of the 9-row subset?
Velocity boundary (h = 0) of each subset at G = 7/3 and G = 0, on the cover: the chart a = 1 (vdim, points) and the
part on a = 0 after removing the two conics (saturation by the conics' product); mod 32003."""
from collections import defaultdict
import common
from common import SUBSETS
from flint import fmpq, fmpq_mpoly_ctx
from qslib import singular
import lifts as X89lifts
from test1 import sing, hf_from

bs, fs = X89lifts.sources((1, 3, 5))
R4 = fmpq_mpoly_ctx.get(("a", "u", "v", "w"))
names = ("a", "u", "v", "w")
for which in ("three", "genuine", "all"):
    for G in (fmpq(7, 3), fmpq(0)):
        polys = []
        for i in SUBSETS[which]:
            acc = defaultdict(fmpq)
            for (a, u, v, e, g), c in bs[i].terms():
                acc[a, u, v, 2*e] += c*2**int(e)*G**int(g)
            polys.append(R4.from_dict({m: c for m, c in acc.items() if c}))
        src = [singular.ring(32003, names), singular.ideal(polys, names, char=32003), """
LIB "primdec.lib";
ideal B = std(I);
ideal C = std(intersect(ideal(a, 2*w^2-u*(u+v)), ideal(a, 2*w^2+v*(u+v))));
ideal Q = std(sat(B, C[1]*C[2]));
ideal Aff = std(subst(I, a, 1));
ring s = 32003, (u, v, w), dp; ideal Aff = imap(r, Aff);
ideal Afs = std(Aff);
list P = minAssGTZ(Afs);
setring r;
""", singular.emit("vaff", "vdim(imap(s,Afs))") if False else "",
               "setring s;", singular.emit("vaff", "vdim(Afs)"), singular.emit("npts", "size(P)"),
               singular.emit("pts", "P"), "setring r;",
               singular.emit("Qdim", "dim(Q)"), singular.emit("Qh", "hilb(Q,1)"), singular.emit("Bh", "hilb(B,1)")]
        v = sing("\n".join(src), f"F {which} {G}")
        q30 = hf_from(v["Qh"], 4, 30)
        b30, b31 = hf_from(v["Bh"], 4, 30), hf_from(v["Bh"], 4, 31)
        print(f"{which} G={G}: boundary HF {b31-b30} n + {b30-30*(b31-b30)}; chart a=1: vdim {v['vaff']} in "
              f"{v['npts']} points {v['pts'][:300]}; residual off the conics: dim(cone) {v['Qdim']}, HF(30) {q30}",
              flush=True)
