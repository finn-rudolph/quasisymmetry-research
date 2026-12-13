"""M181: the weighted count behind the range |n| <= c xi^(-2/3) of Proposition B (proof.md section 4, last remark).

Run from the repository root:  swarm/sw run M181 swarm/M181/weights_check.py

Reads the exact degrees in n of the row coefficients from rows.txt (output of rows.py) and checks, with
lam = sqrt|n| and the weights y:0, d:1, e:2, Pe:3 of the norm
    Ytilde = sup(|y| + |d|/lam + |e|/lam^2 + |Pe|/lam^3):
  X-rows:  every term on y, d, e, Pe is at most lam^2 Ytilde, every term on u, h at most lam (U + h);
  (B6):    R/n is at most lam Ytilde;
  (B7):    T upsilon is at most lam^2 Ytilde = n Ytilde;  T sigma at most lam^4 Ytilde + n (U + h).
This is bookkeeping only; it does not check the estimates (M1)-(M4) themselves.
Exit 3 if rows.txt lacks a row or an exponent is too large.
"""
import ast
import re
import sys
from pathlib import Path

W = {"y": 0, "d": 1, "e": 2, "pe": 3}


def main():
    text = (Path(__file__).parent / "rows.txt").read_text()
    deg = {}
    for m in re.finditer(r"degree in n of the coefficients of (.+?): (\{.*\})", text):
        deg[m.group(1)] = ast.literal_eval(m.group(2))
    need = ["Xy", "Xd", "Xe", "X(Pe)", "Pe", "Pu", "Ps0"]
    if any(k not in deg for k in need):
        print("rows.txt lacks a row:", [k for k in need if k not in deg]); sys.exit(3)
    ok = True

    def exps(row, target_weight):
        """Exponents of lam: on Ytilde for the weighted fields, on U + h for u and h, on S for s0."""
        on_y = max([2 * k + W[g] - target_weight for g, k in deg[row].items() if g in W], default=None)
        on_uh = max([2 * k - target_weight for g, k in deg[row].items() if g in ("u", "h")], default=None)
        return on_y, on_uh

    print("row      weight   lam-exponent on Ytilde (bound 2)   on U + h (bound 1)")
    for row, w in (("Xy", 0), ("Xd", 1), ("Xe", 2), ("X(Pe)", 3)):
        a, b = exps(row, w)
        good = a <= 2 and (b is None or b <= 1)
        ok &= good
        print(f"{row:8s} {w}        {a}                                  {b}      {'OK' if good else 'FAIL'}")
    # (B6): R = Pe - alpha e - (n M + c_y) y - c_d d, divided by n (lam^2); Pe itself has weight 3
    r_exp = max(3, 2 * deg["Pe"]["e"] + 2, 2 * deg["Pe"]["y"] + 0, 2 * deg["Pe"]["d"] + 1) - 2
    good = r_exp <= 1 and deg["Pe"]["u"] == 1 and deg["Pe"]["s0"] == 0 and deg["Pe"]["h"] == 0
    ok &= good
    print(f"(B6)  R/n: lam-exponent on Ytilde {r_exp} (bound 1); u degree 1, s0 and h degree 0   {'OK' if good else 'FAIL'}")
    # (B7): T upsilon = Pu - p_u u,  T sigma = Ps0 - p_u s0
    a, _ = exps("Pu", 0)
    good = a <= 2 and deg["Pu"]["u"] == 0
    ok &= good
    print(f"(B7)  T upsilon: lam-exponent on Ytilde {a} (bound 2), u coefficient free of n   {'OK' if good else 'FAIL'}")
    a, b = exps("Ps0", 0)
    good = a <= 4 and b <= 2 and deg["Ps0"]["s0"] == 0
    ok &= good
    print(f"(B7)  T sigma:   lam-exponent on Ytilde {a} (bound 4), on U + h {b} (bound 2), s0 coefficient free of n   {'OK' if good else 'FAIL'}")
    if not ok:
        print("a check failed"); sys.exit(3)
    print("so |X Ytilde| <= C n Ytilde + C sqrt(n) (U + h); with (M4) U + h <= C n Ytilde + C E_1 the Gronwall exponent is n^(3/2) xi")
    print("all checks passed")


if __name__ == "__main__":
    main()
