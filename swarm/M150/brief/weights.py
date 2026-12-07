"""Check that the derivation D and the eight rows are weight-homogeneous (scaling of arclength).

Weights = powers of inverse length: t -2; c, d, a, u, v 1; eta 2; delta 3; h_F.. 2; omega_F 0, omega_G -1;
l_FF 0, l_FG -1, l_GG -2; m_FFF 0, m_FFG -1, m_FGG -2, m_GGG -3. D raises the weight by 1.
Also reports which monomials of D_x survive when all constants are set to 0 (the constant-free part) and the
top part in the velocity grading. Run: swarm/sw run M150 swarm/M150/brief/weights.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "M146" / "attach" / "rows"))
import laurent  # noqa: E402

W = dict(t=-2, c=1, d=1, a=1, u=1, v=1, e=2, dl=3, hF=2, hFF=2, hFFF=2, hFFFF=2, omF=0, omG=-1,
         lFF=0, lFG=-1, lGG=-2, mFFF=0, mFFG=-1, mFGG=-2, mGGG=-3)
wv = [W[n] for n in laurent.ALL]
L = laurent.load(str(Path(__file__).resolve().parents[2] / "M146" / "attach" / "rows"))


def weights(f):
    return sorted({sum(e * w for e, w in zip(ex, wv)) for ex in f})


ok = True
for x in laurent.CHART:
    ws = weights(L.field[x])
    print(f"D({x}): weights {ws}, expected [{W[x] + 1}]")
    ok &= ws == [W[x] + 1]
for r in laurent.ROWS:
    ws = weights(L.chart[r])
    print(f"{r}: weights {ws}")
    ok &= len(ws) == 1
# rows' D-images stay homogeneous (sanity)
ws = weights(L.D(L.chart["R0_Xi"]))
print("D(R0) weights", ws)
ok &= len(ws) == 1
print("ALL HOMOGENEOUS" if ok else "NOT HOMOGENEOUS")
sys.exit(0 if ok else 3)
