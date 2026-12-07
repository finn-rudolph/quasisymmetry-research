"""M160 first test, part E: X89's own lifts restricted to rows 0-8 (lifts 1, 2, 3, 5): is J_0 still of length 42?
Both directions of X89 (C0, D0) = (3, 5), (2, 3); mod 32003."""
import json
import common
from common import SUBSETS, X89
import lifts as X89lifts
from test1 import cover, projective_report

rels = json.loads((X89 / "lifts.json").read_text())
for which in ("three", "genuine"):
    sub = set(SUBSETS[which])
    use = [r for r in rels if {e[0] for e in r} <= sub]
    print(which, "X89 lifts inside the subset:", [rels.index(r)+1 for r in use], flush=True)
    for pos in ((1, 3, 5), (1, 2, 3)):
        bs, fs = X89lifts.sources(pos)
        I0 = [cover(fs[i]) for i in sorted(sub)]
        L = [cover(X89lifts.corrected(r, bs, fs)) for r in use]
        projective_report(I0+L, f"{which} {pos}: J_0 with {len(L)} X89 lifts")
