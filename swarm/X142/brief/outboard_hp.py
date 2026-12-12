"""X142 brief, first test part 2: the exponentially small (outboard) region in multiprecision (python-flint arb).

kernel_scan.py resolves W_n of the one-circle kernel only where |W| exceeds float64 round-off of the Fourier sums;
for n >= 8 the kernel elements decay by 15-20 orders of magnitude towards the outboard side. Here the even and odd
kernel elements are recomputed by square collocation in arb (prec bits), evaluated on a polar grid in arb, and only
the phase (Q_e, Q_o)/|(Q_e, Q_o)| is passed to float64 (nodal sets of cos(t) Q_e + sin(t) Q_o are the level sets of
the phase, so the scale drops out). Same counts as kernel_scan.py on the whole disk rho <= 0.99: closed interior
nodal curves over a theta grid, local extrema of the phase, common zeros of (Q_e, Q_o) with their winding.

Usage: outboard_hp.py A n M [prec]. Exit status 3 if the collocation residual check fails.
"""
import sys
import time
import numpy as np
import flint
from flint import arb, arb_mat
import contourpy


def detect(Qe, Qo, rhos, als, Nth=360):
    """Closed nodal curves of cos(t) Q_e + sin(t) Q_o on a polar grid (rows rho, columns alpha)."""
    alt = np.concatenate([als - 2 * np.pi, als, als + 2 * np.pi])
    AA, PP = np.meshgrid(alt, rhos, indexing="xy")
    closed, around = [], []
    dr = rhos[1] - rhos[0]
    for t in np.pi * np.arange(Nth) / Nth:
        Z = np.cos(t) * Qe + np.sin(t) * Qo
        Z = np.hstack([Z, Z, Z])
        pts_, codes = contourpy.contour_generator(AA, PP, Z, line_type=contourpy.LineType.SeparateCode).lines(0.0)
        for p, c in zip(pts_, codes):
            if c[-1] == 79:
                if 0 <= p[:, 0].mean() < 2 * np.pi:
                    closed.append((float(t), float(p[:, 1].max())))
            else:
                span = p[:, 0].max() - p[:, 0].min()
                if span > 5.9 * np.pi and p[:, 1].max() < rhos[-1] - 0.5 * dr:
                    around.append((float(t), float(p[:, 1].max())))
    return closed, around


def control():
    """Positive control of detect(): a blob off the centre at theta = 0 and a circle around the centre at
    theta = pi/2 must be found, a field with no closed nodal curve must give none."""
    rhos = np.linspace(0.01, 0.99, 160)
    als = 2 * np.pi * np.arange(720) / 720
    P, A_ = np.meshgrid(rhos, als, indexing="ij")
    X, Y = P * np.cos(A_), P * np.sin(A_)
    blob = (X - 0.5) ** 2 + (Y - 0.2) ** 2 - 0.01
    ring = P - 0.6
    c1, a1 = detect(blob, ring, rhos, als, Nth=8)
    c2, a2 = detect(X - 0.3, Y, rhos, als, Nth=8)
    ok = any(abs(t) < 1e-9 for t, _ in c1) and any(abs(t - np.pi / 2) < 1e-9 for t, _ in a1) and not c2 and not a2
    print(f"control of the closed-curve detector: blob found {any(abs(t) < 1e-9 for t, _ in c1)}, "
          f"ring around the centre found {any(abs(t - np.pi / 2) < 1e-9 for t, _ in a1)}, "
          f"none for a linear field {not c2 and not a2}")
    return ok


def main():
    if not control():
        print("INCOMPLETE: detector control failed")
        sys.exit(3)
    A, n, M = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    prec = int(sys.argv[4]) if len(sys.argv) > 4 else 256
    flint.ctx.prec = prec
    t0 = time.time()
    q2 = arb(1) / arb(A)
    q2 = q2.atanh()
    nu = arb(n) - arb(1) / 2
    pi = arb.pi()
    t2 = (q2 / 2).tanh()

    def F(m, q):
        return (-(q / 2).sinh() ** 2).hypgeom_2f1(-nu, nu + 1, arb(m + 1))

    F2 = [F(m, q2) for m in range(M + 1)]

    def rad(m, q):
        t = (q / 2).tanh()
        Fq = F(m, q)
        Fp = (-nu) * (nu + 1) / (m + 1) * (-(q / 2).sinh() ** 2).hypgeom_2f1(-nu + 1, nu + 2, arb(m + 2))
        tm = (t / t2) ** m
        dtm = arb(0) if m == 0 else m * (t / t2) ** (m - 1) * (1 / (2 * (q / 2).cosh() ** 2)) / t2
        return tm * Fq / F2[m], (dtm * Fq + tm * Fp * (-q.sinh() / 2)) / F2[m]

    def geom(q, al):
        ch, sh, ca, sa = q.cosh(), q.sinh(), al.cos(), al.sin()
        Dn = ch - sh * ca
        R = 1 / Dn
        R_q = -(sh - ch * ca) / Dn ** 2
        R_a = -(sh * sa) / Dn ** 2
        z_q = ch * sa / Dn - sh * sa * (sh - ch * ca) / Dn ** 2
        z_a = sh * ca / Dn - sh * sa * (sh * sa) / Dn ** 2
        det = R_q * z_a - R_a * z_q
        return R, z_a / det, -z_q / det

    # boundary radial data
    yb = [rad(m, q2) for m in range(M + 1)]

    def wrow(al, parity):
        R, q_R, a_R = geom(q2, al)
        row = []
        ms = range(M + 1) if parity == "e" else range(1, M + 1)
        for m in ms:
            y, yp = yb[m]
            if parity == "e":
                ang, dang = (m * al).cos(), -m * (m * al).sin()
            else:
                ang, dang = (m * al).sin(), m * (m * al).cos()
            row.append(q_R * yp * ang + a_R * y * dang + (arb(n) ** 2 - arb(1) / 2) * y * ang / R)
        return row

    def frow(al, parity):
        ms = range(M + 1) if parity == "e" else range(1, M + 1)
        return [yb[m][0] * ((m * al).cos() if parity == "e" else (m * al).sin()) for m in ms]

    coef = {}
    for parity in ("e", "o"):
        N = M + 1 if parity == "e" else M
        # N - 1 collocation points in (0, pi) (both parities are determined by alpha in [0, pi]) + normalization
        rows = [wrow(pi * (j + arb(1) / 2) / (N - 1), parity) for j in range(N - 1)]
        rows.append(frow(pi * 3 / 4 if parity == "o" else pi, parity))
        rhs = arb_mat(N, 1, [0] * (N - 1) + [1])
        c = arb_mat(rows).solve(rhs)
        coef[parity] = [c[i, 0] for i in range(N)]
        # residual check off the collocation points, relative to the size of the boundary row terms
        worst = 0.0
        for j in range(40):
            al = pi * (j + arb(1) / 3) / 40
            row = wrow(al, parity)
            val = sum((r * ci for r, ci in zip(row, coef[parity])), arb(0))
            scale_ = sum((abs(r * ci) for r, ci in zip(row, coef[parity])), arb(0))
            worst = max(worst, float(abs(val).upper()) / float(scale_.mid()))
        print(f"{parity}: collocation N={N}, off-point residual of W relative to its term sizes {worst:.1e}",
              flush=True)
        if not worst < 1e-25:
            print("INCOMPLETE: kernel not resolved to 1e-25 at this M")
            sys.exit(3)
    print(f"kernel solved in {time.time() - t0:.0f} s", flush=True)
    # polar grid
    Nq, Na = 160, 720
    rhos = np.linspace(0.01, 0.99, Nq)
    als = 2 * np.pi * np.arange(Na) / Na
    Qe = np.empty((Nq, Na))
    Qo = np.empty((Nq, Na))
    cosm = arb_mat([[(m * (2 * pi * j / Na)).cos() for j in range(Na)] for m in range(M + 1)])
    sinm = arb_mat([[(m * (2 * pi * j / Na)).sin() for j in range(Na)] for m in range(M + 1)])
    ca = [(2 * pi * j / Na) for j in range(Na)]
    nbad = 0
    for i, r in enumerate(rhos):
        q = q2 * arb(str(r))
        yy = [rad(m, q) for m in range(M + 1)]
        # even: f = sum c_m y cos, f_q = sum c_m y' cos, f_a = -sum m c_m y sin
        ve = arb_mat(1, M + 1, [coef["e"][m] * yy[m][0] for m in range(M + 1)])
        vep = arb_mat(1, M + 1, [coef["e"][m] * yy[m][1] for m in range(M + 1)])
        vea = arb_mat(1, M + 1, [-m * coef["e"][m] * yy[m][0] for m in range(M + 1)])
        vo = arb_mat(1, M + 1, [arb(0)] + [coef["o"][m - 1] * yy[m][0] for m in range(1, M + 1)])
        vop = arb_mat(1, M + 1, [arb(0)] + [coef["o"][m - 1] * yy[m][1] for m in range(1, M + 1)])
        voa = arb_mat(1, M + 1, [arb(0)] + [m * coef["o"][m - 1] * yy[m][0] for m in range(1, M + 1)])
        fe, fep, fea = ve * cosm, vep * cosm, vea * sinm
        fo, fop, foa = vo * sinm, vop * sinm, voa * cosm
        for j in range(Na):
            R, q_R, a_R = geom(q, ca[j])
            c0 = arb(n) ** 2 - arb(1) / 2
            we = q_R * fep[0, j] + a_R * fea[0, j] + c0 * fe[0, j] / R
            wo = q_R * fop[0, j] + a_R * foa[0, j] + c0 * fo[0, j] / R
            if float(we.rad()) + float(wo.rad()) > 1e-6 * float(abs(we.mid()) + abs(wo.mid())):
                nbad += 1
            Qe[i, j] = float(we.mid())
            Qo[i, j] = float(wo.mid())
    print(f"grid evaluated in {time.time() - t0:.0f} s; log10 max|Q| by ring (rho 0.01, 0.5, 0.99): "
          f"{np.log10(np.abs(np.hypot(Qe[0], Qo[0])).max()):.1f} {np.log10(np.hypot(Qe[Nq // 2], Qo[Nq // 2]).max()):.1f} "
          f"{np.log10(np.hypot(Qe[-1], Qo[-1]).max()):.1f}; min over grid of log10 |Q|/max_ring: "
          f"{np.log10((np.hypot(Qe, Qo) / np.hypot(Qe, Qo).max(axis=1, keepdims=True)).min()):.1f}", flush=True)
    print(f"grid points where the arb radius exceeds 1e-6 of |(Q_e, Q_o)|: {nbad} of {Nq * Na}", flush=True)
    if nbad > 0:
        print("INCOMPLETE: phase not determined at some grid points")
        sys.exit(3)
    if len(sys.argv) > 5:
        np.savez(sys.argv[5], Qe=Qe, Qo=Qo, rhos=rhos, als=als, q2=float(q2.mid()))
    # common zeros of (Q_e, Q_o): winding of arg(Q_e + i Q_o) around grid cells (periodic in alpha)
    Th = np.arctan2(Qo, Qe)
    tot = np.zeros((Nq - 1, Na))
    corners = [(0, 0), (0, 1), (1, 1), (1, 0)]
    for k in range(4):
        (a1, b1), (a2, b2) = corners[k], corners[(k + 1) % 4]
        A1 = np.roll(Th, -b1, axis=1)[a1:Nq - 1 + a1]
        A2 = np.roll(Th, -b2, axis=1)[a2:Nq - 1 + a2]
        tot += np.angle(np.exp(1j * (A2 - A1)))
    zpos, zneg = int(np.sum(tot > np.pi)), int(np.sum(tot < -np.pi))
    # closed nodal curves of cos(t) Q_e + sin(t) Q_o: marching squares on the raw values (signs only matter) in
    # the (alpha, rho) rectangle, alpha tiled three times. A closed polygon = a closed curve not around the centre;
    # a line running from the first to the last alpha column without reaching rho = 0.99 = a closed curve around
    # the centre. Lines ending at rho = 0.01 pass the centre (isolated theta only); lines ending at rho = 0.99
    # are attached to the outer boundary (not closed).
    closed, around = detect(Qe, Qo, rhos, als)
    rng = lambda L: f" (theta {min(c[0] for c in L):.3f}..{max(c[0] for c in L):.3f})" if L else ""
    print(f"A={A} n={n} M={M} prec={prec}: closed interior nodal curves over 360 theta: not around the centre "
          f"{len(closed)}{rng(closed)}, around the centre {len(around) // 1}{rng(around)}; "
          f"common zeros (+,-) = ({zpos}, {zneg}); time {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
