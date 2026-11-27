# Last updated 2026-11-27 15:09 by X55
"""Certify rank-three projections at an M36 stage-9 zero."""

import runpy
import sys
from pathlib import Path

import numpy as np
from flint import arb, arb_mat
from scipy.linalg import qr


def infinity_norm_upper(matrix):
    return max(
        sum((abs(matrix[i, j]) for j in range(matrix.ncols())), arb(0)).upper()
        for i in range(matrix.nrows())
    )


def choose_minor(matrix):
    # Floating-point pivoting selects the minor. Arb decides its sign.
    midpoint = np.array([[float(entry.mid()) for entry in row] for row in matrix])
    rows = qr(midpoint.T, pivoting=True)[2][:3]
    columns = qr(midpoint[rows], pivoting=True)[2][:3]
    return rows, columns, arb_mat([[matrix[i][j] for j in columns] for i in rows]).det()


def main():
    m36 = Path(__file__).resolve().parents[1] / "M36"
    sys.path.insert(0, str(m36))
    cert = runpy.run_path(str(m36 / "cert9.py"))
    jet_system = cert["S"]
    assert cert["ok"]
    assert all(abs(cert[name]) > 0 for name in ("W0", "P", "u11", "detQ"))

    # The IFT uses the square block in the original Krawczyk certificate.
    # Use the same row and column scalings for the separate parameter block.
    frozen = sorted(set(cert["free"]) - set(cert["cols"]))
    scales = {index: arb(float(scale)) for index, scale in zip(cert["free"], cert["csc"])}
    size = len(cert["cols"])
    _, derivatives = cert["G_and_DG"](cert["Xbox"], frozen, arb(0))
    parameter_block = arb_mat(size, len(frozen))
    for (i, j), value in derivatives.items():
        parameter_block[i, j] = value * cert["rs_a"][i] * scales[frozen[j]]

    defect = cert["Cm"]
    norm = infinity_norm_upper(defect)
    assert norm < 1
    # The scaled derivative U solves (I - defect) U = rhs.
    rhs = -(cert["Ya"] * parameter_block)
    approximation = rhs + defect * rhs
    tail_factor = norm**2 / (1 - norm)
    tails = [
        (tail_factor * max(abs(rhs[i, j]).upper() for i in range(size))).upper()
        for j in range(len(frozen))
    ]

    coordinates = [
        ("P", jet_system.ic[(0, 2, 0)], 2),
        ("T", jet_system.ic[(1, 1, 0)], -1),
        ("u11", jet_system.iu[0][(1, 0, 0)], 1),
        ("u12", jet_system.iu[0][(0, 1, 0)], 1),
        ("u21", jet_system.iu[1][(1, 0, 0)], 1),
    ]
    unknown_row = {index: i for i, index in enumerate(cert["cols"])}
    projected = []
    for _, index, multiplier in coordinates:
        if index in unknown_row:
            row = unknown_row[index]
            entries = [approximation[row, j] + arb(0, tails[j]) for j in range(len(frozen))]
        else:
            entries = [arb(int(index == parameter)) for parameter in frozen]
        projected.append([entry * scales[index] * multiplier for entry in entries])

    rows, columns, minor = choose_minor(projected)
    print("projection rows:", [coordinates[i][0] for i in rows])
    print("frozen coefficient indices:", [int(frozen[j]) for j in columns])
    print("scaled Jacobian defect bound:", norm.str(8))
    print("second-jet derivative minor:", minor.str(14))
    if not abs(minor) > 0:
        print("INCONCLUSIVE: the minor enclosure contains zero")
        return 3
    print("CERTIFIED: second-jet projection rank is at least 3")

    # Normal form: x = P + u11, y = T + u12, W = -4 y,
    # d = -y (T + u21) - x^2, c = d^3 / W^2. Since c != 0, use
    # dc/c = 3 dd/d - 2 dy/y for the first row.
    x = cert["P"] + cert["u11"]
    y = cert["T"] + cert["u12"]
    transverse = cert["T"] + cert["u21"]
    det_q = cert["detQ"]
    conserved = det_q**3 / (16 * y**2)
    invariant_projection = [[], [], []]
    for dp, dt, du11, du12, du21 in zip(*projected):
        dx = dp + du11
        dy = dt + du12
        dd = -dy * transverse - y * (dt + du21) - 2 * x * dx
        dc = conserved * (3 * dd / det_q - 2 * dy / y)
        for row, derivative in zip(invariant_projection, (dc, dx, dy)):
            row.append(derivative)
    _, columns, minor = choose_minor(invariant_projection)
    print("frozen coefficient indices:", [int(frozen[j]) for j in columns])
    print("(c, x, y) derivative minor (row order selected by pivoting):", minor.str(14))
    if not abs(minor) > 0:
        print("INCONCLUSIVE: the invariant projection minor enclosure contains zero")
        return 3
    print("CERTIFIED: (c, x, y) projection has rank 3")
    return 0


if __name__ == "__main__":
    sys.exit(main())
