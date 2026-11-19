# Last updated 2026-11-19 05:48 by M47 (Claude Opus 5.5)
"""Self-test of pcross2 (coordinates hh, g0, c0, p0) against pcross (h0, g0, p0, l0), stage 8, mod 65521:
(1) numeric slice (hh, g0, c0, p0) = (13/12, 6, 1/6, 1/2) equals (h0, g0, p0, l0) = (1, 6, 1/2, -1/3);
(2) the four-symbol exports agree after the substitution h0 = hh - c0/2, l0 = c0 - p0."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pgen
W = pgen.WORK
c1, n1, r1 = pgen.load_raw(os.path.join(W, "L8_p65521_hh13o12_g06_c01o6_p01o2_znr2.npz"))
c2, n2, r2 = pgen.load_raw(os.path.join(W, "L8_p65521_h01_g06_p01o2_l0m1o3_znr2.npz"))
print("slice: names equal", n1 == n2, "; polys equal", all(a[3] == b[3] for a, b in zip(r1, r2)) and len(r1) == len(r2))
c3, n3, r3 = pgen.load_raw(os.path.join(W, "L8_p65521_hhS_g0S_c0S_p0S_znr2.npz"))
c4, n4, r4 = pgen.load_raw(os.path.join(W, "L8_p65521_h0S_g0S_p0S_l0S_znr2.npz"))
# map the (h0,g0,p0,l0) export into the (hh,g0,c0,p0) ring: h0 -> hh - c0/2, l0 -> c0 - p0
g3 = dict(zip(n3, c3.gens()))
half = pow(2, -1, 65521)
img = []
for n in n4:
    if n == "h0":
        img.append(g3["hh"] - g3["c0"] * half)
    elif n == "l0":
        img.append(g3["c0"] - g3["p0"])
    else:
        img.append(g3[n])
ok = len(r3) == len(r4) and all(a[3] == b[3].compose(*img, ctx=c3) for a, b in zip(r3, r4))
print("four symbols: polys equal after substitution", ok)
