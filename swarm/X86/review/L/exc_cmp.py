"""Fork L (X86 verdict 12): equation-level comparison of own limit equations (exc_lim.py output) with the lane's
first_exceptional_review.txt (data only): is the own H30 (DH30) equation K-proportional to the lane's single H30 (DH30)
position coefficient? K = Q[x]/(p). Also the wf^2 coefficient of own H30 (nonzero in K: both roots).
Usage: exc_cmp.py own.txt position_tag (e.g. 2,3)"""
import sys
from pathlib import Path
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exc_elim import read_eqs, proportional, X, WF, O, ETA, CHI, PX, ROOT  # noqa: E402


def lane_rows():
    out = {}
    w = sp.Symbol("w")
    for line in (ROOT / "swarm" / "X86" / "first_exceptional_review.txt").read_text().splitlines():
        if " position coefficients " in line:
            k, rest = line.split(" position coefficients ")
            items = rest.strip()[1:-1].split(",")
            out[k] = [sp.sympify(i, locals={"x": X, "o": O, "eta": ETA, "chi": CHI}).subs(w, WF) for i in items]
    return out


def main():
    own = read_eqs(sys.argv[1])
    tag = sys.argv[2]
    lane = lane_rows()
    print("lane rows and numbers of position coefficients", {k: len(v) for k, v in lane.items()}, flush=True)
    for k in ("H30", "DH30"):
        e = own[f"{k}@{tag}"]
        print(k, "own K-proportional to lane's", [proportional(sp.expand(e), sp.expand(le)) for le in lane[k]], flush=True)
    # own DH30 = lam * lane DH30 + mu * H30 over K? lam from the o^2 coefficient (absent from H30)
    e, le = sp.expand(own[f"DH30@{tag}"]), sp.expand(lane["DH30"][0])
    co = lambda f: sp.Poly(f, O, WF, ETA, CHI).coeff_monomial(O ** 2)
    res = sp.expand(e * co(le) - le * co(e))
    res = sp.Poly(res, O, WF, ETA, CHI)
    res = sum(sp.rem(sp.expand(c), PX, X) * O ** m[0] * WF ** m[1] * ETA ** m[2] * CHI ** m[3]
              for m, c in zip(res.monoms(), res.coeffs()))
    print("own DH30 in K-span of lane DH30 and H30:", res == 0 or proportional(sp.expand(res), sp.expand(lane["H30"][0])),
          flush=True)
    h = sp.Poly(sp.expand(own[f"H30@{tag}"]), WF)
    print("own H30 wf^2 coefficient mod p:", sp.rem(sp.expand(h.coeff_monomial(WF ** 2)), PX, X), flush=True)
    print("complete")


if __name__ == "__main__":
    main()
