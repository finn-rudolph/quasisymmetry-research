"""M292 check 13 (numerical, float64, CLAIM): the Jacobi field near the edge |r0| -> 1, checked two ways.

For the near-parallel meetings that edge.py resolves (Gamma_1 at A = 1.051002, 1.032594, 1.023221 and Gamma_0 at
A = 1.000103) and one ordinary meeting for comparison (Gamma_1 at A = 5.482675):
 (1) the zeros of J on the orbit before the meeting, from the dense grid and from the solver's own steps;
 (2) J from the linearised equation against the finite difference  d r0 / d r  at fixed (p, q)  (Theorem 4:
     J = d r0/d r at fixed a, b), at 16 points along the orbit; r0 is recomputed by edge.orbit from each
     displaced point. Step h = 0.01 (1 - |r0|).
"""
import sys
import numpy as np

sys.path.insert(0, 'swarm/M292')
from meetings import read185, ab
from edge import orbit


def fd(P, Q, r, h):
    out = []
    for rr in (r - h, r + h):
        p, q = np.exp(P), np.exp(Q)
        o = orbit(p + q, p - q, rr)
        out.append(o)
    lo, hi = out
    if lo['r0'] > 0 and hi['r0'] > 0:
        return -(hi['dp'] - lo['dp'])/(2*h)
    if lo['r0'] < 0 and hi['r0'] < 0:
        return (hi['dm'] - lo['dm'])/(2*h)
    return (hi['r0'] - lo['r0'])/(2*h)


def main():
    data = {}
    for path in ("swarm/M185/brief/scan.txt", "swarm/M185/brief/scan2.txt"):
        for k, v in read185(path).items():
            data.setdefault(k, []).extend(v)
    want = [('Gamma_1', 1.051002), ('Gamma_1', 1.032594), ('Gamma_1', 1.023221), ('Gamma_0', 1.000103),
            ('Gamma_1', 5.482675)]
    worst = 0.0
    for fam, A0 in want:
        A, w, r, th = min(data[fam], key=lambda t: abs(t[0] - A0))
        a, b = ab(A, w)
        o = orbit(a, b, r, full=True)
        g, Y, fwd = o['grid'], o['Y'], o['fwd']
        d = min(o['dp'], o['dm'])
        print(f"== {fam} A={A:.6f} r={r:+.5f}: 1-|r0| = {d:.6e}, sign {'+' if o['r0'] > 0 else '-'}, m = {o['m']}, "
              f"J(x) = {o['J']:+.1e}, Jscale = {o['Jscale']:.1e}, start s1 = {o['s1']:.3f}, J(s1) = {o['J1']:+.6f}, meeting at s = {o['sm']:.4f}")
        J = Y[3]
        iz = np.nonzero(J[:-1]*J[1:] < 0)[0]
        zs = [g[i] - J[i]*(g[i+1] - g[i])/(J[i+1] - J[i]) for i in iz]
        print(f"   zeros of J on (s1, meeting), dense grid: {len(zs)} at s = {', '.join(f'{z:.4f}' for z in zs)}"
              f"{';  one more below s1 (J(s1) < 0)' if o['J1'] < 0 else ''}")
        tt, Jt = fwd.t, fwd.y[3]
        keep = tt < g[-1]
        nst = int(np.sum(Jt[keep][:-1]*Jt[keep][1:] < 0))
        print(f"   zeros of J from the solver steps before the same point: {nst}  ({int(keep.sum())} steps)")
        print("   s, r, J (linearised equation), J (finite difference of r0), difference")
        idx = np.linspace(0, len(g) - 1, 18).astype(int)[1:-1]
        h = 0.01*d
        for i in idx:
            Jfd = fd(Y[0, i], Y[1, i], Y[2, i], h)
            worst = max(worst, abs(Jfd - J[i]))
            print(f"   {g[i]:+9.4f} {Y[2, i]:+10.5f} {J[i]:+.6f} {Jfd:+.6f} {abs(Jfd - J[i]):.1e}")
        sys.stdout.flush()
    print(f"largest |J - finite difference| over all sample points: {worst:.1e}")


if __name__ == '__main__':
    main()
