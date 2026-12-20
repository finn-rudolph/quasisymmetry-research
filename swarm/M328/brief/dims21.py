"""M328 brief. Singular dimensions of R,Q,C alone, + right half, + wrong half, + both, at a sample (21, two ends).

usage: dims21.py N T n"""
import sys, os
sys.path.insert(0, "swarm/M328/brief")
sys.path.insert(0, ".")
from parts21 import build
from qslib import singular
from fractions import Fraction
N, tv, nv = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]); P = 65537
pv, parts = build(N, "QCMN", tv, nv, P)
imag = tv.startswith("j")
def right(l):
    want = "r" if l[0] == "M" else "i"
    if imag and int(l[1:-1]) % 2 == 1:
        want = "i" if want == "r" else "r"
    return l[-1] == want
base = [q for l, q in parts if l[0] in "RQC"]
rt = [q for l, q in parts if l[0] in "MN" and right(l)]
wr = [q for l, q in parts if l[0] in "MN" and not right(l)]
for name, sub in (("RQC", base), ("RQC+right", base + rt), ("RQC+wrong", base + wr), ("all", base + rt + wr)):
    gens = [{tuple(map(int, m)): Fraction(int(c)) for m, c in q.to_dict().items()} for q in sub]
    sc = singular.ring(P, pv, "dp") + "\n" + singular.ideal(gens, pv, char=P, name="I0") + "\nideal G = std(I0);\n"
    sc += singular.emit("dim", "dim(G)") + "\n"
    r = singular.run(sc, timeout=600, max_rss_gb=2.5, cores="12-13")
    print(name, "dim", r.values.get("dim") if r.ok else r.summary()[:150], flush=True)
