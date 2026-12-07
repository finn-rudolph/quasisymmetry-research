"""Terms of each row containing hFFFF (resp. hFFF in row 0): count and the list when short (M160 brief)."""
import common
from generators import data, own
k4, k3 = own.PROF.index("hFFFF"), own.PROF.index("hFFF")
for i in range(24):
    t4 = [(ex, co) for ex, co in data(i) if ex[7+k4]]
    t3 = [(ex, co) for ex, co in data(i) if ex[7+k3]]
    print(i, own.ROWS[i//3], i % 3, "hFFFF terms", len(t4), t4 if len(t4) <= 2 else "", "| hFFF terms", len(t3),
          t3 if len(t3) <= 2 else "")
