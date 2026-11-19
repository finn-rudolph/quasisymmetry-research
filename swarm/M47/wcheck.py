# Last updated 2026-11-19 05:48 by M47 (Claude Opus 5.5)
"""Weights of the raw conditions in a pgen.py cache (theorem.md of M35, Sec. 4: weighted homogeneity with
weights a_m: m, s_m: m + 1, nr_m, ni_m: m, p_m, l_m: m + 1, parameters h0, g0, p0, l0: 1; k0 = 1 dehomogenises).
Per condition: n, label, X-order r, terms, min/max term weight, max degree in the symbolic parameters.

    python swarm/M47/wcheck.py work/<key>.npz"""
import json
import sys

import numpy as np


def weight(name):
    if name in ("h0", "g0", "p0", "l0", "s0"):
        return 1
    if name[0] == "a":
        return int(name[1:])
    if name[0] == "s":
        return int(name[1:]) + 1
    if name[:2] in ("nr", "ni"):
        return int(name[2:])
    if name[0] in "pl":
        return int(name[1:]) + 1
    raise ValueError(name)


def main(path):
    z = np.load(path)
    meta = json.loads(bytes(z["meta"]).decode())
    names = meta["names"]
    w = np.array([weight(n) for n in names])
    par = np.array([n in ("h0", "g0", "p0", "l0") for n in names])
    for i, (n, nm, r) in enumerate(meta["rows"]):
        m = z["m%d" % i].astype(np.int64)
        tw = m @ w
        pd = (m[:, par].sum(axis=1)) if par.any() else np.zeros(len(m), dtype=np.int64)
        print("%2d %-10s r=%d terms %6d  weight %2d..%2d  max param degree %d" % (n, nm, r, len(m), tw.min(), tw.max(),
                                                                                pd.max()))


if __name__ == "__main__":
    main(sys.argv[1])
