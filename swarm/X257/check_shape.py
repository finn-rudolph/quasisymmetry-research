"""Cross-check the coefficient method on the two original unrestricted inputs.

    swarm/sw run X257 swarm/X257/check_shape.py

Read the original Lean rows, reconstruct the shape by its four steps, and
recompute W without guard reduction. Extract each scalar product at the
requested key. The equality here is a check of the calculation in advance
of the Lean reductions, not a proof.
"""
import sys

from compare_rows import DATA, body, unpack
sys.path.insert(0, "lean-pressure/gen")
from clock_disk_shape import corrections, inputs5, wide
from pressure_input_tables import (RO, ZERO, addO, subO, mulO, cstO,
                                   shiftUO, shiftVO, duO, dvO, pscale, padd, pmul)
from pressure_quartic_keys import XlL, reduced


def at(i, j, a, b):
    p = {}
    for (ii, jj), q in a[1].items():
        r = b[1].get((i - ii, j - jj))
        if r:
            p = padd(p, pmul(q, r))
    return cstO(a[0] * b[0], p)


def main():
    pivot, t, a, b = corrections()
    I, X = inputs5()
    _, F = wide()
    L = addO(F[1], pivot)
    assert reduced(L) == reduced(X[1])
    S = addO(F[0], a), subO(L, b), subO(F[2], t)
    W = [addO(xl, mulO(5, I.speed, RO(f))) for xl, f in zip(XlL(5, I, S), S)]

    def component(i, j, derivative, source):
        total = ZERO
        for w, f in zip(W, S):
            total = addO(total, at(i, j, w, derivative(f)))
        return reduced(subO(total, at(i, j, I.density, source)))

    for j, scale in [(2, 4320), (4, 8640)]:
        i = 4 - j
        u = component(i, j + 1, duO, subO(shiftUO(I.radial), shiftVO(I.angular)))
        v = component(i + 1, j, dvO, addO(shiftVO(I.radial), shiftUO(I.angular)))
        numerator = padd(pscale(v[1][0, 0], (i + 1) * u[0]),
                         pscale(u[1][0, 0], -(j + 1) * v[0]))
        N, T = reduced(cstO(6 * u[0] * v[0], numerator))
        name = f"row5{j}"
        row = unpack(body((DATA / f"ClockDiskInputRow5{j}.lean").read_bytes()), name)
        assert N == scale and row == [(c, k) for k, c in sorted(T[0, 0].items())]
        print(name, "scale", N, "all", len(row), "signed terms identical", flush=True)


if __name__ == "__main__":
    main()
