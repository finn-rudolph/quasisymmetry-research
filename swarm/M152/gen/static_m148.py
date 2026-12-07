"""Generator (Singular engine) of cert/static_M148_prop2.json: M148 Prop. 2, the static clause S.

Computes with Singular the weighted leading forms T3, T5 of R3_H04, R5_H22 in the coordinates (a, s=u+v, m=u-v, e),
weights (1,1,2,3), and the identity 64 t^2 T5 - 384 T3 = -8 m^5 t^3 c d (c+d) modulo t*ti-1, c*ci-1, d*di-1, then
writes the certificate (the checker check.py recomputes the forms with its own code and compares).
Run: swarm/sw run M152 swarm/M152/gen/static_m148.py
"""
import hashlib
import json
from pathlib import Path

from qslib import singular

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm/M146/attach/rows"
OUT = ROOT / "swarm/M152/cert/static_M148_prop2.json"
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]

script = f"""
ring R = 0,(z,s,m,a,u,v,e,t,ti,c,ci,d,di,{",".join(CONST)}),dp;
option(noredefine); short = 0;
ideal TOR = std(ideal(t*ti-1,c*ci-1,d*di-1));
execute(read("{ROWS}/rows_chart.txt"));
map sb = R, z,s,m,a,(s+m)/2,(s-m)/2,e,t,ti,c,ci,d,di,{",".join(CONST)};
map gr = R, z,s*z,m*z^2,a*z,u,v,e*z^3,t,ti,c,ci,d,di,{",".join(CONST)};
poly g; matrix cf; int n;
g = sb(R3_H04); g = gr(g); cf = coeffs(g, z); n = nrows(cf); poly T3 = reduce(cf[n,1], TOR); int w3 = n-1;
g = sb(R5_H22); g = gr(g); cf = coeffs(g, z); n = nrows(cf); poly T5 = reduce(cf[n,1], TOR); int w5 = n-1;
poly chk = reduce(64*t^2*T5 - 384*T3 + 8*m^5*t^3*c*d*(c+d), TOR);
{singular.emit("w3", "w3")}
{singular.emit("w5", "w5")}
{singular.emit("T3", "T3")}
{singular.emit("T5", "T5")}
{singular.emit("chk", "chk")}
"""
res = singular.run(script, timeout=300)
assert res.ok, res.summary()
v = res.values
assert v["w3"] == "10" and v["w5"] == "10" and v["chk"] == "0", v
print("Singular: T3, T5 of weight 10; identity OK;", res.summary())
sha = hashlib.sha256((ROWS / "rows_chart.txt").read_bytes()).hexdigest()
cert = {
    "format": "M152/1",
    "id": "5d4db2d5/M148-Prop2/type-a",
    "node": "5d4db2d5 (dominance half; M148 Secs. 1-7), Prop. 2: no place at infinity of type (a)",
    "stratum": "place nu at infinity of the generic fibre of S -> B (dim S = 3, B a surface), centre (0:1:-1:0:0); "
               "by Lemma 2 C(S) = K_B(a), m = u - v = mu2 a^2 + ..., mu2 != 0, s = u + v = s1 a + s0, eta = e3 a^3 + ...",
    "case_split": "M148 Prop. 1 gives five centre types (a)-(e) (hand); at type (a) Lemma 2 and the centre give "
                  "deg Q = 2 and deg_a eta <= 3 (hand); this certificate is the one identity of Prop. 2",
    "lemma_clause": "S (static), coordinates (a,s,m,e), weights (1,1,2,3), eps = 1/a, positions of weight 0 (in K_B)",
    "input": {"dir": "../../M146/attach/rows", "sha256": {"rows_chart.txt": sha}},
    "ring": {"vars": ["s", "m", "a", "e", "t", "ti", "c", "ci", "d", "di"] + CONST, "constants": CONST},
    "chart": {"kind": "static",
              "substitution": {"t": "t", "ti": "ti", "c": "c", "ci": "ci", "d": "d", "di": "di", "a": "a",
                               "u": "(s+m)/2", "v": "(s-m)/2", "e": "e"},
              "inverse_pairs": [["t", "ti"], ["c", "ci"], ["d", "di"]]},
    "residuals": [
        {"name": "T3", "expr": "R3_H04", "weights": {"a": 1, "s": 1, "m": 2, "e": 3}, "top_weight": 10},
        {"name": "T5", "expr": "R5_H22", "weights": {"a": 1, "s": 1, "m": 2, "e": 3}, "top_weight": 10}],
    "steps": [
        {"op": "expect", "eq": "T3", "value": v["T3"], "what": "the leading form of R3 (Singular)"},
        {"op": "expect", "eq": "T5", "value": v["T5"], "what": "the leading form of R5 (Singular)"},
        {"op": "identity", "kind": "identity with stored cofactors",
         "cofactors": {"T5": "64*t^2", "T3": "-384"},
         "target": "-8*m^5*t^3*c*d*(c+d)",
         "conclusion": "the residues (1, s1, mu2, e3) of (a,s,m,e)*eps^w kill T3, T5 (clause S), so "
                       "mu2^5 t^3 c d (c+d) = 0 in K_B; mu2 != 0, so B = {c+d=0}, against F(t,cd) = 0 (M148 Prop. 2)"}],
}
OUT.write_text(json.dumps(cert, indent=1) + "\n")
print("wrote", OUT.relative_to(ROOT))
