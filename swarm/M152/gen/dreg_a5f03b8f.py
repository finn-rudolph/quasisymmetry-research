"""Generator (M152) of cert/dreg_a5f03b8f_first.json: the D-regular pilot (lemma clause R), first step of
[a5f03b8f] (X75 regular_position_prime.md, first display, and level two), in the canonical chart.

Place: a D-regular prime over t = 0 with c, d bounded (hence a, u, v bounded, Dc/c bounded).  Free differential
symbols c_j = D^j c, d_j, a_j; T = t, D T = T (2(c + d - a) - dl T); ci0 = 1/c0, di0 = 1/d0 (Laurent symbols, the
residuals are multiplied by c^al d^be T^g until no inverse symbol is left in ANY coefficient).
Residue-field equations (R(iii)): the lowest T-coefficient of
  Da = D(a) - D_a,   Dv' = c d t (D(v) - D_v),   and of Q = 16 c^2 d t^2 (D(e) - D_e) + Dv' (whose T^0 cancels).
Engine: gen/dreg_series.py (own exact differential-polynomial arithmetic with a common denominator c0^al d0^be).
Run: swarm/sw run M152 swarm/M152/gen/dreg_a5f03b8f.py
"""
import hashlib
import json
import sys
from pathlib import Path

sys.argv = sys.argv[:1] + ["6"]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dreg_series as DS  # noqa: E402

ROOT = DS.ROOT
OUT = ROOT / "swarm/M152/cert/dreg_a5f03b8f_first.json"


def shifted(x):
    P = x.lift(x.al, x.be)
    m0 = min(P)
    return {m - m0: p for m, p in P.items()}, (x.al, x.be, -m0)


def main():
    G = DS.G
    field = DS.laurent._read(DS.ROWS / "field.txt", DS.names)
    vals = dict(DS.VAL)
    vals["_names"] = DS.names
    A = DS.evaluate(field["A"], vals)
    u, v = DS.u, DS.v
    eta = (u.D() + u * u - A).reduce()
    vals["e"] = eta
    Da = (DS.a.D() - DS.evaluate(field["D_a"], vals)).reduce()
    Dv = (v.D() - DS.evaluate(field["D_v"], vals)).reduce()
    De = (eta.D() - DS.evaluate(field["D_e"], vals)).reduce()
    Pa, ma = shifted(Da)
    Pv, mv = shifted(Dv)
    Pe, me = shifted(De)
    assert ma == (0, 0, 0) and mv == (1, 1, 1) and me == (2, 1, 2), (ma, mv, me)
    assert Pe[0] * 16 + Pv[0] == 0
    Q1 = 16 * Pe[1] + Pv[1]
    L = -8 * Pv[0]
    a0, c0, d0, hF, hFF, oF, oG = (G[n] for n in ("a0", "c0", "d0", "hF", "hFF", "omF", "omG"))
    rhs = (4 - oF) * a0 ** 2 - 3 * a0 * (c0 + d0) + 5 * hF - hFF - 2 * oG * hF * a0
    assert L == G["c1"] + G["d1"] - rhs, L
    print("Da[0] =", Pa[0], "\nDv[0] =", Pv[0], "\nQ[1] =", len(Q1), "terms", flush=True)
    Jmax = 6
    sym = [f"{h}{j}" for h in "cda" for j in range(Jmax + 1)]
    cder = {f"{h}{j}": f"{h}{j+1}" for h in "cda" for j in range(Jmax)}
    cder.update({"ci0": "-ci0^2*c1", "di0": "-di0^2*d1"})
    sha = {f: hashlib.sha256((DS.ROWS / f).read_bytes()).hexdigest() for f in ("field.txt",)}
    cert = {
        "format": "M152/1",
        "id": "a5f03b8f/first-step/congruence",
        "node": "a5f03b8f (X78 regular_center.md), first step = X75 regular_position_prime.md: level two and the "
                "first display (the C3 equation for the residue of c+d)",
        "stratum": "a D-regular prime (shift >= 0) of an invariant variety over t = 0 with c, d in O, c d != 0",
        "case_split": "none inside; the hypotheses (D-regular, c, d bounded) are the leaf's; a, u, v, Dc/c, Dd/d are "
                      "then in O (lemma R(i) and D(m^n) in m^n), which the chart uses",
        "lemma_clause": "R (congruences, lowest coefficients only; R(iii) also for the combination Q whose T^0 "
                        "coefficient cancels in A), E (any ramification: t = T is not a uniformizer, only an element of m)",
        "input": {"dir": "../../M146/attach/rows", "sha256": sha},
        "ring": {"vars": sym + ["ci0", "di0"] + list(DS.CONST), "constants": list(DS.CONST)},
        "chart": {
            "kind": "congruence",
            "uniformizer": "T",
            "series": {"c": {"val": 0, "coeffs": ["c0"], "tail": "exact"},
                       "d": {"val": 0, "coeffs": ["d0"], "tail": "exact"},
                       "a": {"val": 0, "coeffs": ["a0"], "tail": "exact"},
                       "ci": {"val": 0, "coeffs": ["ci0"], "tail": "exact"},
                       "di": {"val": 0, "coeffs": ["di0"], "tail": "exact"}},
            "D_uniformizer": "T*(2*(c + d - a) - dl*T)",
            "coefficient_derivation": cder,
            "inverse_pairs": [["c0", "ci0"], ["d0", "di0"]],
            "canonical_in_definitions": ["A"],
            "define": [["t", "T"], ["ti", "1/T"], ["sigma", "dl*t + 2*(c - d)"], ["u", "D(c)*ci - sigma"],
                       ["v", "D(d)*di + sigma"], ["e", "D(u) + u^2 - A"]],
            "field_check": ["D(t) - D_t", "D(c) - D_c", "D(d) - D_d", "D(u) - D_u"],
            "D_form": "D-regular: D(O) in O, D(m) in m; T = t in m with D(t)/t = 2(c+d-a) - dl t in O; the symbols "
                      "c_j, d_j, a_j stand for D^j c, D^j d, D^j a (elements of O), so ev: A -> O is a differential "
                      "homomorphism (lemma R(ii))",
        },
        "residuals": [
            {"name": "Da", "expr": "D(a) - D_a", "orders": [0, 0]},
            {"name": "Dv", "expr": "c*d*t*(D(v) - D_v)", "orders": [0, 0]},
            {"name": "Q", "expr": "16*c^2*d*t^2*(D(e) - D_e) + c*d*t*(D(v) - D_v)", "orders": [1, 1]}],
        "steps": [
            {"op": "expect", "eq": "Da[0]", "value": str(Pa[0]), "what": "level two: dX = h - X^2 in the residue field"},
            {"op": "expect", "eq": "Dv[0]", "value": str(Pv[0])},
            {"op": "expect", "eq": "Q[1]", "value": str(Q1),
             "what": "a residue relation one T-order lower (R(iii) after an exact cancellation); not used by X75"},
            {"op": "identity", "kind": "identity with stored cofactors", "cofactors": {"Dv[0]": "-8"},
             "target": "c1 + d1 - ((4 - omF)*a0^2 - 3*a0*(c0 + d0) + 5*hF - hFF - 2*omG*hF*a0)",
             "conclusion": "in the residue field, with S = c+d, X = a (= residue of x = a + dl t/2), o = omF, "
                           "f = hFF, g = omG, h = hF: dS = (4-o) X^2 - 3 X S + 5h - f - 2ghX, X75's first display, "
                           "and dX = h - X^2 (Da). X75's second display (the cubic) is NOT reproduced here: open"}],
    }
    OUT.write_text(json.dumps(cert, indent=1) + "\n")
    print("wrote", OUT.relative_to(ROOT), OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
