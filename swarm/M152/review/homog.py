"""M152 referee: are all type-(ii) coefficient equations (referee's own Singular derivation) weighted homogeneous
for the certificate's dilation weights?  (Needed for the referee's own split x0 = 0 / x0 = 1 in full_modp.py.)
Usage: python homog.py TYPE2_OUT"""
import re, sys
from fractions import Fraction
W = dict(v1=1, v2=2, v3=3, v4=4, v5=5, v6=6, v7=7, w0=1, w1=2, w2=3, w3=4, w4=5, w5=6, w6=7, w7=8, x0=1, x1=2, x2=3,
         x3=4, x4=5, x5=6, x6=7, x7=8, dl=3, hF=2, hFF=2, hFFF=2, hFFFF=2, omF=0, omG=-1, lFF=0, lFG=-1, lGG=-2,
         mFFF=0, mFFG=-1, mFGG=-2, mGGG=-3)
TERM = re.compile(r"\s*([+-]?)\s*([^+-]+)")
n, bad, wts = 0, [], {}
for line in open(sys.argv[1]):
    p = line.split(" ", 3)
    if p[0] != "C" or p[1].startswith("chk_") or p[3].strip() == "0":
        continue
    s, pos, ws = p[3].strip().replace(" ", ""), 0, set()
    while pos < len(s):
        m = TERM.match(s, pos)
        w = 0
        for f in m.group(2).split("*"):
            mm = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)(\^(\d+))?", f)
            if mm:
                w += W[mm.group(1)] * int(mm.group(3) or 1)
        ws.add(w)
        pos = m.end()
    n += 1
    wts[f"{p[1]}[{p[2]}]"] = sorted(ws)
    if len(ws) != 1:
        bad.append((p[1], p[2], sorted(ws)))
print(n, "nonzero equations; not weighted homogeneous:", len(bad), bad[:3])
print("weights:", " ".join(f"{k}:{v[0]}" for k, v in wts.items() if len(v) == 1))
