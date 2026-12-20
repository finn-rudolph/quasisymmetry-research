"""M292 check 9 (numerical, float64): two consequences tested on the recorded meetings of other lanes.

(a) Sturm bound (structure.md, Corollary 5): the m-th meeting on an orbit has x_m <= j_{0,m} (m-th zero of J_0).
    Read (x, m) for every resolved row of meetings.txt and report the largest x - j_{0,m}.
(b) Connection formula (structure.md section 6) at actual meetings of Gamma_3 beta and Gamma_1: measure the
    amplitude c^2 at X = 6000 on the orbit through the meeting and compare
        sin(Theta)   with   cosh(c0'/2) exp(-pi c^2/16),
    Theta taken from the frame (lib.cell), independently of r0.
"""
import re
import sys
import numpy as np
from scipy.special import jn_zeros, gammaln

sys.path.insert(0, 'swarm/M292')
from lib import cell
from p3 import monodromy, forward


def main():
    rows = []
    src = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M292/meetings.txt'
    print('reading', src)
    for line in open(src):
        t = line.split()
        if len(t) == 10 and re.match(r'^[\d.]+$', t[0]):
            rows.append((float(t[0]), float(t[3]), int(t[8])))
    mmax = max(m for _, _, m in rows)
    jz = jn_zeros(0, mmax)
    worst = max(x - jz[m-1] for _, x, m in rows)
    tight = min(jz[m-1] - x for _, x, m in rows)
    print(f'(a) {len(rows)} resolved meetings, sheets 1..{mmax}: max (x - j_0m) = {worst:+.4f} '
          f'(bound holds iff negative); smallest margin j_0m - x = {tight:.4f}')
    # is x also above the previous Bessel zero? (not claimed; reported)
    below = sum(1 for _, x, m in rows if m > 1 and x < jz[m-2])
    print(f'    rows with x below the previous zero j_0,m-1 (not excluded by the bound): {below}')

    print('(b) family, A, Theta/pi (frame), c^2 measured, c0\', sin Theta, cosh(c0\'/2) exp(-pi c^2/16), rel.diff')
    pts = [('Gamma_3 beta', 3.142363, 0.032704, 1.24425), ('Gamma_3 beta', 7.82034525, 0.01713711, 2.77039331),
           ('Gamma_3 beta', 13.97741136, 0.01017190, 4.41914313), ('Gamma_3 beta', 4.354651, 0.201225, 1.12381),
           ('Gamma_3 alpha', 2.35381202, 0.42003734, -0.67909090),
           ('Gamma_1', 9.276410539098, np.sqrt(0.041621323798), 0.808189973437),
           ('Gamma_0', 1.569499156945, np.sqrt(0.518498336584), 0.501193889866)]
    for fam, A, w, r in pts:
        D = np.sqrt(A*A-1); a, b = np.sqrt(A+D)/w, np.sqrt(A-D)/w
        c, z, e, Y, M = cell(a, b, r, rtol=1e-13)
        th = np.arccos(c)
        r0, c0 = monodromy(a, b, r)
        X = 6000.0
        sol = forward(r0, c0, X)
        s = np.linspace(np.log(X/3), np.log(X), 40001)
        U, rr = sol.sol(s)[:2]
        xx = np.exp(s)
        c2 = (4*rr*rr/xx + 2*xx*(np.cosh(U) - 1)).mean()
        c0p = c0 - 6*r0*np.log(2) + 2*(gammaln((1-r0)/2) - gammaln((1+r0)/2))
        rhs = np.cosh(c0p/2)*np.exp(-np.pi*c2/16)
        print(f'    {fam:<13s} A={A:<10.6f} {th/np.pi:.8f}  c2={c2:.6f}  c0\'={c0p:+.5f}  {np.sin(th):.7f}  {rhs:.7f}  '
              f'{abs(rhs-np.sin(th))/np.sin(th):.1e}')


if __name__ == '__main__':
    main()
