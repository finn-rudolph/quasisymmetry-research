"""Fork L (X86 verdict 12): exact check that the A^1 coefficient of every limit row on the (W30, W31) graph vanishes
for ALL rates (U, V symbolic), so that a_1(g, Z) = 0 identically in g (not only at g = 0): the 3 x 3 determinant
of the (n, z, A) linear parts of W30, W31 and the row vanishes identically. Own engine (fork F's own_fin.Own),
top homogeneous part as in exc_lim.py, and also the full rows. Usage: exc_cov.py P1|P2"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Own, P1, P2  # noqa: E402

KEYS = ("W30", "W31", "H30", "DH30", "H41", "H42", "DW30", "DW31", "DH41", "DH42")


def main():
    prof = P1 if sys.argv[1] == "P1" else P2
    ch = Own(5, prof)
    r = ch.r
    names = r.names
    deg = {"c": 1, "d": 1, "ic": -1, "id": -1, "z": -1, "A": -1, "T": -2}
    dvec = [deg.get(nm, 0) for nm in names]
    for mode in ("top", "full"):
        cov = {}
        for k in KEYS:
            f = ch.row(k)
            if mode == "top":
                terms = list(f.terms())
                ds = [sum(a * b for a, b in zip(e, dvec)) for e, _ in terms]
                m = max(ds)
                f = r.zero
                for (e, c), dd in zip(terms, ds):
                    if dd == m:
                        mon = r.ctx.constant(c)
                        for nm, kk in zip(names, e):
                            if kk:
                                mon = mon * r.g[nm] ** kk
                        f += mon
                f = r.red(f)
            lin = r.part(f, 1)
            assert r.part(f, 0) == 0, (k, "static term")
            cov[k] = [r.coeff(lin, v, 1) for v in ("n", "z", "A")]
            for v in cov[k]:
                assert r.part(v, 0) == v, (k, "covector entry not static")
        (a1, a2, a3), (b1, b2, b3) = cov["W30"], cov["W31"]
        print(mode, "W30 n-entry nonzero:", a1 != 0, "(n,z) minor of W30, W31 nonzero:", r.red(a1 * b2 - a2 * b1) != 0,
              flush=True)
        for k in KEYS[2:]:
            c1, c2, c3 = cov[k]
            det = r.red(a1 * (b2 * c3 - b3 * c2) - a2 * (b1 * c3 - b3 * c1) + a3 * (b1 * c2 - b2 * c1))
            print(mode, k, "linear part zero:", all(v == 0 for v in cov[k]), "det with W30, W31 identically zero:",
                  det == 0, flush=True)
    print("complete")


if __name__ == "__main__":
    main()
