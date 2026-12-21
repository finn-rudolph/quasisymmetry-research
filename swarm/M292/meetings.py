"""M292 (numerical, float64, CLAIM): the recorded meeting points of Gamma_0, Gamma_1 (M185 scans) and Gamma_3
(M278 closure_scan2) in Painleve III coordinates.

For each meeting: (a, b, r), x = sqrt(a^2-b^2), U, exponent r0 (Theta/pi = (1+r0)/2), conjugate constant c0,
sheet index m = 1 + number of zeros of the Jacobi field J on (0, x) and J itself at the point (should be ~0).
Reads float data of other lanes; no certification.
"""
import re
import sys
import numpy as np

sys.path.insert(0, 'swarm/M292')
from lib import cell
from p3 import monodromy, forward, to_xU


def ab(A, w):
    D = np.sqrt(A*A - 1)
    return np.sqrt(A + D)/w, np.sqrt(A - D)/w


def read185(path):
    out, fam = {}, None
    for line in open(path):
        m = re.match(r"===== (Gamma_\d)", line)
        if m:
            fam = m.group(1); out.setdefault(fam, [])
        m = re.search(r"coplanar: A=([-+\d.e]+) r=([-+\d.e]+) x=([-+\d.e]+).*theta/pi=([-+\d.e]+)", line)
        if m and fam:
            A, r, x, th = (float(t) for t in m.groups())
            out[fam].append((A, np.sqrt(x), r, th))
    return out


def read278(path):
    out, comp = {}, None
    for line in open(path):
        m = re.match(r"component (\w+):", line)
        if m:
            comp = 'Gamma_3 ' + m.group(1); out[comp] = []
        m = re.search(r"MEET A=([-+\d.]+) v=([-+\d.]+) W=([-+\d.]+).*angle_over_pi=([-+\d.]+)", line)
        if m and comp:
            A, v, W, th = (float(t) for t in m.groups())
            out[comp].append((A, W, v, th))
    return out


def main():
    data = {}
    for p in ("swarm/M185/brief/scan.txt", "swarm/M185/brief/scan2.txt"):
        for k, v in read185(p).items():
            data.setdefault(k, []).extend(v)
    data.update(read278("swarm/M278/closure_scan2.txt"))
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for fam, pts in data.items():
        print(f"== {fam}: {len(pts)} recorded meetings (showing up to {limit})")
        print("   A          omega      r          x        U         theta/pi(src)  (1+r0)/2      c0          m   J(x)")
        pts = sorted(pts)
        step = max(1, len(pts)//limit)
        rows = []
        for A, w, r, th in pts[::step]:
            a, b = ab(A, w)
            x, U = to_xU(a, b)
            try:
                r0, c0 = monodromy(a, b, r)
                if abs(r0) > 0.999999:
                    print(f"   {A:<10.6f} {w:<10.6f} {r:<+10.5f} {x:<8.4f} {U:<9.5f} {th:<14.9f} |r0| within 1e-6 of 1: not resolved in float64")
                    continue
                sol = forward(r0, c0, x)
                Js = sol.y[2]
                m = 1 + int(np.sum(Js[:-2]*Js[1:-1] < 0))
                # the last sign change may be the zero at x itself
                J = Js[-1]
                rows.append((A, x, r0, c0, m))
                print(f"   {A:<10.6f} {w:<10.6f} {r:<+10.5f} {x:<8.4f} {U:<9.5f} {th:<14.9f} {(1+r0)/2:<13.9f} {c0:<+11.6f} {m:<3d} {J:+.1e}")
            except Exception as ex:      # noqa
                print(f"   {A:<10.6f} {w:<10.6f} {r:<+10.5f} failed: {ex}")
        if len(rows) > 3:
            R = np.array(rows)
            print(f"   range of r0: [{R[:,2].min():+.4f}, {R[:,2].max():+.4f}];  range of c0: [{R[:,3].min():+.4f}, {R[:,3].max():+.4f}]")
        sys.stdout.flush()


if __name__ == '__main__':
    main()
