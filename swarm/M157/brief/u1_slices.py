#!/usr/bin/env python3
"""M157 brief writer: small Frenet quadrupoles at m <= 1/2 (M137's family U1 on the edge q = m), on rational slices.

At a place with x ~ X k^m, l ~ L k^m, z ~ Z k^m (0 < m <= 1/2; k = 1/t) one Frenet quadrupole can cancel at the
leading order (M137: Z = +-(2m+1)X/m, here c0 = 0 or d0 = 0).  M137's faces exclude the edge q = m, 0 < m < 1/2
(W11 face 5m^2 + 8m + 2 up to guard monomials) and, at m = q = 1/2, leave only the spinning residue.  Here, on the
slices m = 1/2, 1/3, 1/4, 2/5, in the M155 referee's engine (M155 chart: x, l, w = c - d with t = p^e), with the
division-free raw rows (C3, W11 from X73's res_L45.json via X88's section; the eight M146 rows R0..R7, which are
division-free in the twisted jets) and Da: the lowest coefficients of each residual at d0 = 0 (and at c0 = 0),
eliminated in Singular with x0 != 0 and dl != 0.  Expected: the unit ideal on every slice (no place), and, without
W11, a nonempty variety at m = 1/2 (M155's S = 4 branch: W11 is what excludes it).
"""
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(ROOT / "swarm/M155/review"))
from w11_raw_iii import twisted  # noqa: E402
from engine import Eng, CONSTS, load_twisted  # noqa: E402
from qslib import singular  # noqa: E402

SLICES = {"1/2": (2, 1), "1/3": (3, 1), "1/4": (4, 1), "2/5": (5, 2)}   # m: (e, shift) with t = p^e, x ~ p^-shift
ROWS8 = ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]


def lowest(eng, poly):
    F, s = eng.evaluate(poly)
    i = next(i for i, x in enumerate(F) if x != 0)
    return i - s, F[i]


def main():
    w11, _, _ = twisted("L4_W11")
    c3, _, _ = twisted("C3")
    tw = load_twisted()
    res = {"W11": w11, "C3": c3, "Da": tw["Da"]["poly"]}
    res.update({r: tw[r]["poly"] for r in ROWS8})
    for mtxt, (e, sh) in SLICES.items():
        m = Fraction(mtxt)
        assert Fraction(sh, e) == m
        names = ["x0", "l0", "w0", "x1", "l1", "w1"] + CONSTS
        eng = Eng(names, 2 + 4 * sh, e, None, -sh, None)
        g = eng.g
        ser = {k: [g[f"{k}0"], g[f"{k}1"]] for k in "xlw"}
        eng.setup(*(eng.series(ser[k] + [eng.zero] * (eng.M - 2), sh) for k in "xlw"))
        nominal = {}
        for nm, poly in res.items():
            o, f = lowest(eng, poly)
            assert all(f.degrees()[names.index(v)] == 0 for v in ("x1", "l1", "w1")), (nm, "tail in the lowest coefficient")
            nominal[nm] = (o, f)
        for side in ("d0=0", "c0=0"):
            # d0 = (x0 - l0/2 - w0)/2 = 0 or c0 = (x0 - l0/2 + w0)/2 = 0
            w0 = (g["x0"] - g["l0"] / 2) * (1 if side == "d0=0" else -1)
            sub = [w0 if v == "w0" else g[v] for v in names]
            eqs = {nm: (o, f.compose(*sub)) for nm, (o, f) in nominal.items()}
            eqs = {nm: v for nm, v in eqs.items() if v[1] != 0}
            # nominal order check: an equation is informative at its lowest order whatever the lower coefficients
            line = ", ".join(f"{nm}@p^{o}" for nm, (o, f) in nominal.items())
            print(f"m = {mtxt}, {side}: nominal orders {line}; vanishing identically at {side}: "
                  f"{sorted(set(nominal) - set(eqs)) or 'none'}")
            for subset in (list(eqs), [r for r in eqs if r != "W11"]):
                polys = [str(eqs[nm][1]).replace("**", "^") for nm in subset]
                script = f"""
ring r = 0, (hFFF,hFFFF,mFFF,mFFG,mFGG,mGGG,lFF,lFG,lGG,omG,hF,hFF,omF,l0,dl,x0,ih), dp;
ideal I = {', '.join(polys)}, ih*dl*x0 - 1;
ideal G = std(I);
{singular.emit("unit", "(reduce(1, G) == 0)")}
{singular.emit("dim", "dim(G)")}
ideal E = eliminate(I, hFFF*hFFFF*mFFF*mFFG*mFGG*mGGG*lFF*lFG*lGG*omG*hF*hFF*ih);
{singular.emit("elim", "E")}
"""
                run = singular.run(script, timeout=600, max_rss_gb=2, cores="0-11")
                if not run.ok:
                    print("   NOT OK:", run.reason)
                    sys.exit(3)
                tag = "all residuals" if "W11" in subset else "without W11"
                print(f"   {tag}: unit ideal = {run.values['unit']}, dim {run.values['dim']}; "
                      f"eliminant in (omF, l0, dl, x0): {run.values['elim']}")


if __name__ == "__main__":
    main()
