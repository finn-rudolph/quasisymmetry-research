"""M154: second engine for the first transverse coefficient of the combination
   Lambda = (H40 - 93 C3/2) - 13 (H30 - 38 C3/3)/2  =  H40 - 13 H30/2 + 215 C3/6
at h_F = 0, on the leading stratum of the sub-wall node, where lGG and mGGG are free (X78's bounded-spin stratum
has lGG = -g^2, mGGG = 2 g^3 in addition).  Engine: X78's regular_transverse.py (class Normal; raw rows through
X75's alt1_faces), not the engine of swarm/M154/lane/subwall_first.py.  S = c + d = t s0 and D^2 Y - x(P + 2 b g) = t z0
with s_j, z_j free symbols; the output is the coefficient of t.  lGG, mGGG are set to polynomial values off X78's
stratum: lGG = -g^2 + e, mFGG = -4 lGG, mGGG = 2 g^3 + m, for several rational (e, m).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78").resolve()))
from flint import fmpq
from regular_transverse import Normal

for e, mm in ((fmpq(0), fmpq(0)), (fmpq(7, 3), fmpq(0)), (fmpq(-5, 2), fmpq(11, 7)), (fmpq(3), fmpq(-4, 9))):
    m = Normal(True)
    g = m.v["g"]
    zero = m.ring.constant(0)
    lgg = -g**2 + e
    m.env["lGG"] = (lgg, zero)
    m.env["mFGG"] = (-4*lgg, zero)
    m.env["mGGG"] = (2*g**3 + mm, zero)
    r = {k: m.row(k) for k in ("C3", "H30", "H40")}
    lam = r["H40"] - fmpq(13, 2)*r["H30"] + fmpq(215, 6)*r["C3"]
    print(f"lGG = -g^2 + {e}, mGGG = 2 g^3 + {mm}: t-coefficient of Lambda =", lam)
    print("    C3 :", r["C3"])
    print("    H30:", r["H30"])
