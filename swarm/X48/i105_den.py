# Last updated 2026-11-27 09:15 by X48
"""Factor first-order denominators and certify exact cancellation on pivot overlaps."""
from i105_exact import FREE, Laurent
from i105_order2 import load_normal
from i105_geometry import primitive, shape


def main():
    ring = Laurent(FREE)
    _, _, ns, _, _, _, _, delta, n, _ = load_normal(ring)
    d = primitive(delta, ring)
    fac = d.factor()[1]
    print("exact delta factor list:", [(shape(f), k) for f,k in fac], flush=True)
    print("common canceled factors of the full vector:", flush=True)
    for f, k in fac:
        genuinely_polar = []
        for name, a in zip(ns, n):
            for _ in range(k):
                a, r = ring.divide(a, f)
                if r:
                    genuinely_polar.append(name)
                    break
        print(shape(f), k, "polar coordinates", genuinely_polar, flush=True)
        if len(f) == 25:
            print("exact rank factor candidate:", f, flush=True)


if __name__ == "__main__":
    main()
