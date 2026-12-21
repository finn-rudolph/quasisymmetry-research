"""M292 first test: read the meeting points recorded by M278 (Gamma_3, closure_scan2.txt) and
M185 (Gamma_0, Gamma_1, brief/scan*.txt); report the trend of the meeting angle at the ends and
the distance of each angle to the nearest p/q with q <= 12. Float data only (CLAIM level)."""
import re, sys
from fractions import Fraction

def nearest(t, Q=12):
    best = None
    for q in range(1, Q + 1):
        p = round(t * q)
        d = abs(t - p / q)
        if best is None or d < best[0]:
            best = (d, Fraction(p, q))
    return best

def gamma3(path):
    comp, out = None, {}
    for line in open(path):
        m = re.match(r"component (\w+):", line)
        if m:
            comp = m.group(1); out[comp] = []
        m = re.search(r"MEET A=([-+\d.]+) v=([-+\d.]+) W=([-+\d.]+).*angle_over_pi=([-+\d.]+)", line)
        if m and comp:
            out[comp].append(tuple(float(x) for x in m.groups()))
    return out

g = gamma3("swarm/M278/closure_scan2.txt")
for comp, pts in g.items():
    print(f"Gamma_3 component {comp}: {len(pts)} meetings")
    if not pts:
        continue
    pts.sort()
    lo = [p for p in pts if p[3] < 0.5]; hi = [p for p in pts if p[3] >= 0.5]
    for name, s in (("theta<1/2", lo), ("theta>=1/2", hi)):
        if s:
            print(f"  {name}: {len(s)} pts, A in [{s[0][0]:.4f},{s[-1][0]:.4f}], "
                  f"theta/pi at min A {s[0][3]:.6f}, at max A {s[-1][3]:.6f}, W at max A {s[-1][2]:.5f}")
    ds = sorted((nearest(p[3])[0], p) for p in pts)
    for d, p in ds[:5]:
        print(f"  closest to q<=12: A={p[0]:.6f} theta/pi={p[3]:.8f} nearest {nearest(p[3])[1]} dist {d:.2e}")
    # range swept by theta/pi in (0,1/2] after folding theta -> min(theta, 1-theta)
    f = [min(p[3], 1 - p[3]) for p in pts]
    print(f"  folded theta/pi range [{min(f):.5f},{max(f):.5f}]")
    # rationals q<=12 inside the folded range
    rs = sorted({Fraction(p, q) for q in range(1, 13) for p in range(0, q + 1)
                 if min(f) <= p / q <= max(f)})
    print(f"  rationals q<=12 inside the folded range: {len(rs)}")
