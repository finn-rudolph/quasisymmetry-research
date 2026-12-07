"""Generator (M146's Python loader laurent.py, exact Fractions) of cert/static_M146_6.4_scaling.json.

M146 lane/result.md Sec. 6.4 (ACCEPTED): at the weights (t,c,d,a,u,v,eta) = (-2,1,1,1,1,1,2) the leading forms are
  lead R0 = -a^3 (2 lFG + omF omG),  lead R_{3+j} = -(1/24) binom(4,j) t^-j a^4 (3 mFGG + 2 omG lFG + 3 omF lGG + omF omG^2).
This script recomputes all eight leading forms from rows_chart.txt (Laurent exponents, t ti = 1 cancelled) and writes
the certificate; check.py recomputes them with its own parser and compares.
Run: swarm/sw run M152 swarm/M152/gen/static_scaling.py
"""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm/M146/attach/rows"
sys.path.insert(0, str(ROWS))
import laurent  # noqa: E402

OUT = ROOT / "swarm/M152/cert/static_M146_6.4_scaling.json"
W = {"t": -2, "c": 1, "d": 1, "a": 1, "u": 1, "v": 1, "e": 2}
NAMES = laurent.ALL
INVN = {"t": "ti", "c": "ci", "d": "di"}


def text(poly):
    terms = []
    for ex, co in sorted(poly.items(), reverse=True):
        fs = []
        for n, e in zip(NAMES, ex):
            if e == 0:
                continue
            m, e2 = (INVN[n], -e) if e < 0 else (n, e)
            fs.append(m if e2 == 1 else f"{m}^{e2}")
        mon = "*".join(fs)
        c = str(co)
        if not mon:
            terms.append(c)
        elif co == 1:
            terms.append(mon)
        elif co == -1:
            terms.append("-" + mon)
        else:
            terms.append(f"{c}*{mon}")
    return " + ".join(terms).replace("+ -", "- ")


def main():
    rows = laurent._read(ROWS / "rows_chart.txt", NAMES)
    forms = {}
    for name in laurent.ROWS:
        f = rows[name]
        best, top = None, {}
        for ex, co in f.items():
            w = sum(W.get(n, 0) * e for n, e in zip(NAMES, ex))
            if best is None or w > best:
                best, top = w, {ex: co}
            elif w == best:
                top[ex] = co
        forms[name] = (best, top)
        print(name, "top weight", best, ":", text(top), flush=True)
    # M146's displayed forms
    from math import comb
    K0 = "(2*lFG + omF*omG)"
    K1 = "(3*mFGG + 2*omG*lFG + 3*omF*lGG + omF*omG^2)"
    claim = {"R0_Xi": (3, f"-a^3*{K0}")}
    for j, n in enumerate(["R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]):
        claim[n] = (4 + 2 * j, f"-{Fraction(comb(4, j), 24)}*ti^{j}*a^4*{K1}".replace("ti^0*", ""))
    sha = hashlib.sha256((ROWS / "rows_chart.txt").read_bytes()).hexdigest()
    weights = {"t": -2, "ti": 2, "c": 1, "ci": -1, "d": 1, "di": -1, "a": 1, "u": 1, "v": 1, "e": 2}
    residuals, steps = [], []
    for n, (wt, form) in claim.items():
        assert forms[n][0] == wt, (n, forms[n][0], wt)
        residuals.append({"name": f"L{n[1]}", "expr": n, "weights": weights, "top_weight": wt})
        steps.append({"op": "expect", "eq": f"L{n[1]}", "value": form, "what": f"M146 Sec. 6.4: lead {n}"})
    steps.append({"op": "identity", "kind": "identity with stored cofactors",
                  "cofactors": {"L0": "-1"}, "target": f"a^3*{K0}",
                  "conclusion": "clause S at a place with nu(t) = 2n, nu(a) = -n exactly, nu(c), nu(d), nu(u), nu(v) >= -n, "
                                "nu(eta) >= -2n (n > 0): the leading forms are monomials in a, t times a constant factor, "
                                "so 2 lFG + omF omG = 0 (from L0) and 3 mFGG + 2 omG lFG + 3 omF lGG + omF omG^2 = 0 "
                                "(from each of L3..L7: the expects above)"})
    CONST = list(laurent.CONST)
    cert = {
        "format": "M152/1",
        "id": "M146-6.4/scaling",
        "node": "58f63063, pole type (iii) (x unbounded): the first constraints (M146 lane/result.md Sec. 6.4, "
                "ACCEPTED); the rest of type (iii) (M137 faces, residue polynomials, lex Groebner) is not in this "
                "certificate",
        "stratum": "a place with nu(t) = 2n, nu(c) = nu(d) = nu(a) = -n, nu(u), nu(v) >= -n, nu(eta) >= -2n (n > 0)",
        "case_split": "none inside; that type (iii) has these valuations is X73's/M146's hand reading",
        "lemma_clause": "S (static weighted leading forms; weights (t,c,d,a,u,v,eta) = (-2,1,1,1,1,1,2))",
        "input": {"dir": "../../M146/attach/rows", "sha256": {"rows_chart.txt": sha}},
        "ring": {"vars": ["t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e"] + CONST, "constants": CONST},
        "chart": {"kind": "static",
                  "substitution": {k: k for k in ["t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e"]},
                  "inverse_pairs": [["t", "ti"], ["c", "ci"], ["d", "di"]]},
        "residuals": residuals,
        "steps": steps,
    }
    OUT.write_text(json.dumps(cert, indent=1) + "\n")
    print("wrote", OUT.relative_to(ROOT), OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
