"""Generator (Singular engine) of cert/static_M148_prop3_side{1,2}_w{1,2,3}.json: M148 Prop. 3 (families (b), (c)),
checks C1-C3 of M148's fam_bc.sing redone as certificates of clause S (with the next-order comparison as a lincomb).

For side s and weights (a, small, V, rho) = (k, k, k+1, 2k) (k = 1, 2, 3):
  L0, L1 = weighted leading forms of R0, R1 in (a, small, V, rho), eta = rho - A (side 1) or A - rho (side 2);
  L0 = cof0 * Lam, L1 = cof1 * Lam (stored, compared by the checker);
  X  = leading form of R1*cof0 - R0*cof1 (the Lam parts cancel; weight w0 + w1 - 3 when k = 1);
  then the checker pivots L0 on rho (unit t^2 c d V^2, declared nonzero) and normalizes a = 1 (dilation), and
  compares X with the stored target (unit) * Theta.
Run: swarm/sw run M152 swarm/M152/gen/static_m148_prop3.py
"""
import hashlib
import json
from pathlib import Path

from qslib import singular

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm/M146/attach/rows"
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
C = ",".join(CONST)


def run(side, k):
    sm, V, X = ("u", "v", "d") if side == 1 else ("v", "u", "c")
    ws, wV, wr = k, k + 1, 2 * k
    lam = f"9*a^2+12*a*{sm}+8*{sm}^2+8*{X}*{V}-8*rho" if k == 1 else f"9*a^2+12*a*{sm}+8*{sm}^2-8*rho"
    eta = "rho-A" if side == 1 else "A-rho"
    gu = f"u*z^{ws}" if side == 1 else f"u*z^{wV}"
    gv = f"v*z^{wV}" if side == 1 else f"v*z^{ws}"
    script = f"""
ring R = 0,(z,rho,a,u,v,e,t,ti,c,ci,d,di,{C}),dp;
option(noredefine); short = 0;
ideal TOR = std(ideal(t*ti-1,c*ci-1,d*di-1));
execute(read("{ROWS}/field.txt"));
execute(read("{ROWS}/rows_chart.txt"));
map sb = R, z,rho,a,u,v,{eta},t,ti,c,ci,d,di,{C};
map gr = R, z,rho*z^{wr},a*z^{ws},{gu},{gv},e,t,ti,c,ci,d,di,{C};
poly g; matrix cf; int n;
poly S0 = sb(R0_Xi); S0 = reduce(S0, TOR); poly S1 = sb(R1_W12); S1 = reduce(S1, TOR);
g = gr(S0); cf = coeffs(g, z); n = nrows(cf); list A0 = list(reduce(cf[n,1],TOR), n-1);
g = gr(S1); cf = coeffs(g, z); n = nrows(cf); list A1 = list(reduce(cf[n,1],TOR), n-1);
poly Lam = {lam};
poly cof0 = A0[1]/Lam; poly cof1 = A1[1]/Lam;
int ok = (cof0*Lam == A0[1]) and (cof1*Lam == A1[1]);
poly Xc = reduce(S1*cof0 - S0*cof1, TOR);
g = gr(Xc); cf = coeffs(g, z); n = nrows(cf); list AX = list(reduce(cf[n,1],TOR), n-1);
{singular.emit("ok", "ok")}
{singular.emit("w0", "A0[2]")}
{singular.emit("w1", "A1[2]")}
{singular.emit("wX", "AX[2]")}
{singular.emit("cof0", "cof0")}
{singular.emit("cof1", "cof1")}
{singular.emit("L0", "A0[1]")}
{singular.emit("L1", "A1[1]")}
{singular.emit("X", "AX[1]")}
"""
    r = singular.run(script, timeout=600)
    assert r.ok, r.summary()
    v = r.values
    assert v["ok"] == "1", v
    return v, lam, sm, V, X


def pivot_target(v, lam, sm, V, X, side, k):
    """the generator's own computation (Singular) of what the checker's pivot + normalize produce, and its factor"""
    m = f"t^2*c*d*{V}^2" if v["cof0"].replace("-", "").startswith("2*") or True else None
    script = f"""
ring R = 0,(rho,a,u,v,t,ti,c,ci,d,di,{C}),dp;
option(noredefine); short = 0;
ideal TOR = std(ideal(t*ti-1,c*ci-1,d*di-1));
poly L0 = {v["L0"]}; poly Xf = {v["X"]};
poly sl = diff(L0, rho); poly rest = L0 - sl*rho;
poly m = {m}; number cc = leadcoef(sl); poly chk = sl - cc*m;
int dg = deg(Xf, intvec(1,0,0,0,0,0,0,0,0,0,{",".join("0"*1 for _ in CONST)}));
matrix cf = coeffs(Xf, rho); int i; poly F = 0;
for (i = 1; i <= nrows(cf); i++) {{ F = F + cf[i,1] * (-rest/cc)^(i-1) * m^(dg-i+1); }}
F = reduce(subst(F, a, 1), TOR);
poly Theta = {"256*u*v*d+96*u^2+328*v*d+104*u-81" if (k == 1 and side == 1) else
               "256*v*u*c+96*v^2+328*u*c+104*v-81" if k == 1 else ("96*u^2+104*u-81" if side == 1 else "96*v^2+104*v-81")};
poly quo = F / Theta; int ok2 = (quo*Theta == F) and (quo != 0);
{singular.emit("chk", "chk")}
{singular.emit("ok2", "ok2")}
{singular.emit("F", "F")}
{singular.emit("quo", "quo")}
{singular.emit("Theta", "Theta")}
"""
    r = singular.run(script, timeout=300)
    assert r.ok, r.summary()
    w = r.values
    assert w["chk"] == "0" and w["ok2"] == "1", w
    return m, w


def main():
    sha = {f: hashlib.sha256((ROWS / f).read_bytes()).hexdigest() for f in ("field.txt", "rows_chart.txt")}
    for side in (1, 2):
        for k in (1, 2, 3):
            v, lam, sm, V, X = run(side, k)
            m, w = pivot_target(v, lam, sm, V, X, side, k)
            print(f"side {side} k {k}: weights {v['w0']}, {v['w1']}, X {v['wX']}; cof0 {v['cof0']}, cof1 {v['cof1']}; "
                  f"final = ({w['quo']}) * Theta", flush=True)
            wts = {"a": k, sm: k, V: k + 1, "rho": 2 * k, "t": 0, "ti": 0, "c": 0, "ci": 0, "d": 0, "di": 0}
            fam = "b" if side == 1 else "c"
            point = "(1, u1, mu, rho2)" if k == 1 else "(1, u1, mu, rho^(2))"
            cert = {
                "format": "M152/1",
                "id": f"5d4db2d5/M148-Prop3/side{side}/w{k}",
                "node": "5d4db2d5 (dominance half; M148 Secs. 1-7), Prop. 3: no place of type (b) or (c); "
                        f"fam_bc.sing C1-C3, family ({fam}), weights (a, small, V, rho) = ({k},{k},{k+1},{2*k})",
                "stratum": f"a place at infinity of type ({fam}) of the generic fibre with residues {point} of "
                           f"(a, {sm}, {V}, rho) eps^w, mu != 0" + (" (theta = 2)" if k == 1 else
                                                                   f" (theta = {'3/2' if k == 2 else '4/3'}, after adjoining a^(1/{k}))"),
                "case_split": "M148 Prop. 1 (centres), the Newton polygon of (3.5) (theta in {2, 3/2, 4/3}, "
                              "Lam_2 = 0 if theta != 2) and the rationality arguments after (3.7) are hand steps",
                "lemma_clause": "S (static leading forms, twice: R0 and the combination R1 cof0 - R0 cof1, whose "
                                "leading forms cancel by construction); E for k = 2, 3 (a^(1/k))",
                "input": {"dir": "../../M146/attach/rows", "sha256": sha},
                "ring": {"vars": ["rho", "a", "u", "v", "t", "ti", "c", "ci", "d", "di", "ia", "iV"] + CONST,
                         "constants": CONST},
                "nonzero": {"a": "ia", V: "iV", "t": "ti", "c": "ci", "d": "di"},
                "chart": {"kind": "static",
                          "substitution": {"t": "t", "ti": "ti", "c": "c", "ci": "ci", "d": "d", "di": "di", "a": "a",
                                           "u": "u", "v": "v", "e": "rho - A" if side == 1 else "A - rho"},
                          "inverse_pairs": [["t", "ti"], ["c", "ci"], ["d", "di"]]},
                "residuals": [
                    {"name": "L0", "expr": "R0_Xi", "weights": wts, "top_weight": int(v["w0"])},
                    {"name": "L1", "expr": "R1_W12", "weights": wts, "top_weight": int(v["w1"])},
                    {"name": "X", "expr": f"R1_W12*({v['cof0']}) - R0_Xi*({v['cof1']})", "weights": wts,
                     "top_weight": int(v["wX"])}],
                "steps": [
                    {"op": "expect", "eq": "L0", "value": f"({v['cof0']})*({lam})", "what": "C1/C3 for R0"},
                    {"op": "expect", "eq": "L1", "value": f"({v['cof1']})*({lam})", "what": "C1/C3 for R1"},
                    {"op": "pivot", "eq": "L0", "var": "rho", "unit": m,
                     "what": "the residue of rho/a^2 from Lam = 0 (clause S on R0)"},
                    {"op": "drop_zero"},
                    {"op": "keep", "eqs": ["X"]},
                    {"op": "normalize", "var": "a", "weights": {kk: vv for kk, vv in wts.items() if vv},
                     "what": "residues (1, ...): a eps^k -> 1"},
                    {"op": "identity", "kind": "identity with stored cofactors", "cofactors": {"X": "1"},
                     "target": f"({w['quo']})*({w['Theta']})",
                     "conclusion": f"clause S on X = R1 cof0 - R0 cof1: its leading form vanishes at the residues; "
                                   f"the unit factor ({w['quo']}) is nonzero (t, c, d in K_B^*, mu != 0), so "
                                   f"Theta = {w['Theta']} = 0 (M148 (C2)/(C3); the contradiction is M148's hand "
                                   f"argument with (3.6), (3.7) and lambda in Q)"}],
            }
            out = ROOT / f"swarm/M152/cert/static_M148_prop3_side{side}_w{k}.json"
            out.write_text(json.dumps(cert, indent=1) + "\n")
            print("wrote", out.relative_to(ROOT), out.stat().st_size, "bytes", flush=True)


if __name__ == "__main__":
    main()
