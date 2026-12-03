"""Nullity of the V-stage restricted to fixed vanishing order at the axis."""

import json
import random

from flint import nmod_mat

from meridional import meridional_matrix
from axis_strata import generic


def main():
    gen = random.Random(792)
    cases = [(key, generic(gen, circular=circular)[0]) for key, circular in
             [("generic", False), ("round", True)]]
    cases += [(f"Solovev_c{c}", dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -8-2*c]))
              for c in (2, 4)]
    for L in [6, 7, 8, 9, 10, 11, 13]:
        for name, data in cases:
            M, _, columns = meridional_matrix(L, 40009, **data)
            dims = []
            for m in range(L):
                sub = M[:, [i for i, (_, xy) in enumerate(columns) if sum(xy) >= m]]
                dims.append(sub.shape[1] - nmod_mat(sub.tolist(), 40009).rank())
            print(json.dumps(dict(case=name, L=L, null_by_order=dims)), flush=True)
    print("PASS")


if __name__ == "__main__":
    main()
