"""M277. Shape of the certified closed members: winding about the symmetry axis and a knot invariant.

Run: swarm/sw run M277 swarm/M277/knot_type.py > swarm/M277/knot_type.txt
For each member (closed_certified.json, and the member of forcefree_certify.txt) the scaled curve (arclength t = om l)
is integrated in float64 (RK4, 4000 steps per cell) over q cells.  The cell map x(t + pi) = R x(t) + c is fitted
(Kabsch); its axis is the symmetry axis.  Reported: rotation angle of R, least distance of the curve from the axis,
the winding number of the curve about the axis, whether the polar angle is monotone (then the curve is a closed braid
on |winding| strands; one strand means unknotted), and, from a generic planar projection of a polygon with 300 q
vertices, the crossing number of the projection, the writhe and the knot determinant |Alexander(-1)| (1 for the
unknot, 3 for the trefoil, 5 for the figure-eight and the (2,5) torus knot).
Evidence level: numerical (float64).  The integers reported are stable under the discretisation used here
(repeated with 150 q vertices and a second projection); this is not a proof.
"""
import json
import re

import numpy as np

import sys

if len(sys.argv) > 1:  # other certificate files: swarm/sw run M277 swarm/M277/knot_type.py FILE.json ... > knot_type2.txt
    recs = [r for fn in sys.argv[1:] for r in json.load(open(fn)) if r.get("certified_closed")]
else:
    recs = json.load(open("swarm/M277/closed_certified.json"))
    recs.insert(0, dict(kind="ff", p=1, q=3, a="[2.1404341079214699078 +/- 1.47e-20]", b="[0.5544058631890631635 +/- 2.58e-20]",
                        rho="[-0.31827749922245536730279 +/- 4.95e-24]"))


def mid(s):
    return float(re.match(r"\[(-?[0-9.]+) \+/-", s).group(1))


def curve(a, b, rho, q, nper):
    def rhs(t, y):
        k1 = ((a + b) * np.cos((rho - 1) * t) + (a - b) * np.cos((rho + 1) * t)) / 2
        k2 = ((a + b) * np.sin((rho - 1) * t) + (a - b) * np.sin((rho + 1) * t)) / 2
        o = np.empty(12)
        o[0:3] = y[3:6]; o[3:6] = k1 * y[6:9] + k2 * y[9:12]; o[6:9] = -k1 * y[3:6]; o[9:12] = -k2 * y[3:6]
        return o
    y = np.zeros(12); y[5] = 1; y[6] = 1; y[10] = 1
    n = q * nper
    h = q * np.pi / n
    pts = np.empty((n + 1, 3)); pts[0] = y[:3]
    for i in range(n):
        t = i * h
        k1 = rhs(t, y); k2 = rhs(t + h / 2, y + h / 2 * k1); k3 = rhs(t + h / 2, y + h / 2 * k2); k4 = rhs(t + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts[i + 1] = y[:3]
    return pts


def kabsch(P, Q):
    cp, cq = P.mean(0), Q.mean(0)
    H = (P - cp).T @ (Q - cq)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    return R, cq - R @ cp


def knot_det(poly, direction):
    """determinant of the knot given as a closed polygon, from the projection along `direction` (colouring matrix)."""
    dvec = direction / np.linalg.norm(direction)
    e1 = np.cross(dvec, [0.3, 0.5, 0.81]); e1 /= np.linalg.norm(e1)
    e2 = np.cross(dvec, e1)
    X = np.stack([poly @ e1, poly @ e2], 1)
    Z = poly @ dvec
    n = len(poly)
    cross = []  # (under edge index, parameter on under edge, over edge index, sign)
    for i in range(n):
        p1, p2 = X[i], X[(i + 1) % n]
        r = p2 - p1
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            q1, q2 = X[j], X[(j + 1) % n]
            s = q2 - q1
            den = r[0] * s[1] - r[1] * s[0]
            if abs(den) < 1e-14:
                continue
            w = q1 - p1
            t = (w[0] * s[1] - w[1] * s[0]) / den
            u = (w[0] * r[1] - w[1] * r[0]) / den
            if 0 <= t < 1 and 0 <= u < 1:
                zi = Z[i] + t * (Z[(i + 1) % n] - Z[i])
                zj = Z[j] + u * (Z[(j + 1) % n] - Z[j])
                sg = np.sign(den) * (1 if zi > zj else -1)
                if zi < zj:
                    cross.append((i, t, j, sg))
                else:
                    cross.append((j, u, i, sg))
    c = len(cross)
    if c == 0:
        return 0, 0, 1
    # arcs: cut the knot at each undercrossing
    unders = sorted((i + t, k) for k, (i, t, j, sg) in enumerate(cross))
    pos = [u for u, _ in unders]

    def arc_of(edge_param):
        # index of the arc containing the parameter value (arcs are between consecutive undercrossings)
        k = np.searchsorted(pos, edge_param, side="right") % c
        return k
    M = np.zeros((c, c))
    for row, (upos, k) in enumerate(unders):
        i, t, j, sg = cross[k]
        over = arc_of(j + 0.5)
        ain = row            # arc ending at this undercrossing
        aout = (row + 1) % c  # arc starting here
        M[row, over] += 2
        M[row, ain] -= 1
        M[row, aout] -= 1
    det = abs(round(np.linalg.det(M[1:, 1:]))) if c > 1 else 1
    writhe = int(sum(sg for (_, _, _, sg) in cross))
    return c, writhe, int(det)


for r in recs:
    a, b, rho, q = mid(r["a"]), mid(r["b"]), mid(r["rho"]), r["q"]
    nper = 4000
    P = curve(a, b, rho, q, nper)
    clo = np.linalg.norm(P[-1] - P[0])
    R, c = kabsch(P[:nper:20], P[nper:2 * nper:20])
    fit = np.abs(P[nper:2 * nper:20] - (P[:nper:20] @ R.T + c)).max()
    ang = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))
    wv, V = np.linalg.eig(R)
    u = np.real(V[:, np.argmin(np.abs(wv - 1))]); u /= np.linalg.norm(u)
    # point on the axis: centroid of the closed curve (invariant under the cell map)
    x0 = P[:-1].mean(0)
    D = P[:-1] - x0
    perp = D - np.outer(D @ u, u)
    dist = np.linalg.norm(perp, axis=1)
    e1 = perp[0] / dist[0]; e2 = np.cross(u, e1)
    phi = np.unwrap(np.arctan2(perp @ e2, perp @ e1))
    dphi = np.diff(np.concatenate([phi, [phi[0] + 2 * np.pi * round((phi[-1] - phi[0]) / (2 * np.pi))]]))
    wind = round((phi[-1] + dphi[-1] - phi[0]) / (2 * np.pi))
    mono = bool((dphi > 0).all() or (dphi < 0).all())
    out = []
    for nv, direction in ((300, u + 0.37 * e1 + 0.11 * e2), (150, u - 0.23 * e1 + 0.41 * e2), (300, e1 + 0.29 * u + 0.17 * e2)):
        poly = P[:-1][:: (q * nper) // (nv * q)]
        out.append(knot_det(poly, direction))
    print(f"{r['kind']} p/q = {r['p']}/{q}: closure {clo:.1e}; cell map fit {fit:.1e}; rotation angle / pi = {ang / np.pi:.6f}; "
          f"least distance from the axis {dist.min():.4f} (largest {dist.max():.4f}); winding about the axis {wind}; "
          f"polar angle monotone: {mono}; (crossings, writhe, determinant) for three projections: {out}", flush=True)
