#!/usr/bin/env python3
"""Negative controls for check.py (M152; this copy runs them against swarm/M155/check.py, M155).  For each certificate given:
  1. the certificate as it is: must PASS;
  2. a perturbed row: one monomial added to a canonical polynomial the certificate uses: must FAIL;
  3. a perturbed certificate: the first stored polynomial of an `expect`, `lincomb` or `unit` step changed by +1
     (or, if none, the first pivot's variable renamed): must FAIL.
Perturbed copies go to a temporary directory; paths in them are made absolute.

  4. with --exploits: wrong certificates that probe the step semantics and the header (the referee's eleven from
     review/exploits.py, rebuilt here from cert/dreg_a5f03b8f_first.json), six of mine (two from
     cert/static_M148_prop2.json), the referee's nine addendum probes (review/exploits2.py), two variants of its
     probes 1-2 with a correct chart, one more coverage probe, five probes of mine of the Laurent chart header (from cert/curve_ii_alt2.json),
     one rule probe (inverse symbol weight in a dilation) and X93's pivot counterexample (M172): each must FAIL
     with a FAIL line.

Usage: swarm/sw run M152 swarm/M152/controls.py cert/A.json [B.json ...] [NAME:TERM ...] [--incomplete=B.json]
       [--exploits]
Exit status 0 iff every control behaves as required.
"""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECK = HERE / "check.py"


def run(args):
    """-> (status, line): status PASS, INCOMPLETE (only open branches) or FAIL"""
    r = subprocess.run([sys.executable, str(CHECK)] + args, capture_output=True, text=True)
    lines = r.stdout.splitlines()
    for ln in lines:
        if ln.startswith("FAIL") and "open branch" not in ln:
            return "FAIL", ln
    for ln in lines:
        if ln.startswith("INCOMPLETE"):
            return "INCOMPLETE", ln
    for ln in lines:
        if ln.startswith("PASS"):
            return ("PASS" if r.returncode == 0 else "FAIL"), ln
    return "FAIL", (r.stdout[-300:] + r.stderr[-300:]).replace("\n", " ")


def perturbations(cert):
    """one perturbed copy per kind of stored datum: the first expect, lincomb multiplier, reduce remainder and
    unit/identity cofactor found in the step tree (depth first)"""
    found = {}

    def walk(steps, path):
        for i, st in enumerate(steps):
            op = st["op"]
            kind = {"identity": "unit"}.get(op, op)
            if kind in ("expect", "lincomb", "reduce", "unit") and kind not in found:
                if kind != "unit" or isinstance(st.get("cofactors"), dict):
                    found[kind] = path + [i]
            if op == "split":
                for key in ("zero", "nonzero", "one"):
                    if key in st:
                        walk(st[key], path + [i, key])
                for j, br in enumerate(st.get("branches", [])):
                    walk(br.get("steps", []), path + [i, "branches", j, "steps"])
    walk(cert["steps"], [])
    out = []
    for kind, path in found.items():
        c = copy.deepcopy(cert)
        node = c["steps"]
        for k in path[:-1]:
            node = node[k]
        st = node[path[-1]]
        if kind == "expect":
            st["value"] = f"({st['value']}) + 1"
            what = f"expect {st['eq']} + 1"
        elif kind == "lincomb":
            n, co = st["terms"][0]
            st["terms"][0] = [n, f"({co}) + 1"]
            what = f"lincomb {st['name']}: multiplier of {n} + 1"
        elif kind == "reduce":
            k0 = next(iter(st["remainders"]))
            st["remainders"][k0] = f"({st['remainders'][k0]}) + 1"
            what = f"reduce: remainder of {k0} + 1"
        else:
            k0 = next(iter(st["cofactors"]))
            st["cofactors"][k0] = f"({st['cofactors'][k0]}) + 1"
            what = f"{st['op']}: cofactor of {k0} + 1"
        out.append((c, what))
    return out


def exploits(certdir):
    """(name, certificate) pairs, each wrong; a correct checker must FAIL every one"""
    base = json.loads((certdir / "dreg_a5f03b8f_first.json").read_text())
    base["input"]["dir"] = str((certdir / base["input"]["dir"]).resolve())
    out = []

    def case(name):
        c = copy.deepcopy(base)
        out.append((name, c))
        return c
    # the referee's eleven (review/exploits.py)
    c = case("gcd_different_variables")
    c["ring"]["vars"] += ["X1", "X2"]
    c["steps"] = [{"op": "define", "var": "X1", "expr": "1"}, {"op": "define", "var": "X2", "expr": "2"},
                  {"op": "gcd", "name": "g", "eqs": ["def:X1", "def:X2"]}, {"op": "unit", "cofactors": {"g": "1"}}]
    c = case("shared_inverse_symbol")
    c["ring"]["vars"] += ["i1"]
    c["nonzero"] = {"hF": "i1", "-hF": "i1"}
    c["steps"] = [{"op": "unit", "cofactors": {"nonzero:hF": "-1/2", "nonzero:-hF": "-1/2"}}]
    c = case("inverse_not_fresh")
    c["nonzero"] = {"hF": "a0"}
    c["steps"] = [{"op": "expect", "eq": "Da[0]", "value": "a0^2 + a1 - hF"}, {"op": "pivot", "eq": "Da[0]", "var": "a1"},
                  {"op": "unit", "cofactors": {"nonzero:hF": "-1"}}]
    c = case("residual_not_a_row")
    c["residuals"] = c["residuals"] + [{"name": "bogus", "expr": "T/T", "orders": [0, 0]}]
    c["steps"] = [{"op": "unit", "cofactors": {"bogus[0]": "1"}}]
    c = case("residual_shifted_by_constant")
    c["residuals"][0] = {"name": "Da", "expr": "D(a) - D_a + 1", "orders": [0, 0]}
    c["steps"] = [{"op": "expect", "eq": "Da[0]", "value": "a0^2 + a1 - hF + 1"},
                  {"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 + a1 - hF + 1"}]
    c = case("chart_symbol_declared_constant")
    c["ring"]["constants"] = c["ring"]["constants"] + ["a0"]
    del c["chart"]["coefficient_derivation"]["a0"]
    c["steps"] = [{"op": "expect", "eq": "Da[0]", "value": "a0^2 - hF"},
                  {"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 - hF"}]
    c = case("chart_redefined_field_check_dropped")
    c["chart"]["define"] = [[n, ("0" if n == "u" else e)] for n, e in c["chart"]["define"]]
    c["chart"]["field_check"] = []
    c["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 + a1 - hF"}]
    c = case("wrong_D_of_T_no_field_check")
    c["chart"]["field_check"] = []
    c["chart"]["D_uniformizer"] = "T*(c + d)"
    c["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 + a1 - hF"}]
    c = case("inverse_is_chart_symbol")
    c["nonzero"] = {"hF": "a1", "-hF": "a1"}
    c["steps"] = [{"op": "unit", "cofactors": {"nonzero:hF": "-1/2", "nonzero:-hF": "-1/2"}}]
    c = case("inverse_is_chart_symbol_single")
    c["nonzero"] = {"hF": "a0"}
    c["steps"] = [{"op": "identity", "cofactors": {"nonzero:hF": "1"}, "target": "hF*a0 - 1"}]
    c = case("divide_by_non_hypothesis")
    c["nonzero"] = {"a0 + 1": "ia"}
    c["ring"]["vars"] += ["ia"]
    c["steps"] = [{"op": "divide", "eq": "Da[0]", "by": "a0"}, {"op": "unit", "cofactors": {"Da[0]": "0"}}]
    # mine: the freshness rules inside the step tree, and two more header probes
    c = case("split_inverse_occurs_in_equation")
    c["ring"]["vars"] += ["X1"]
    c["steps"] = [{"op": "define", "var": "X1", "expr": "1"},
                  {"op": "split", "kind": "zero_nonzero", "poly": "hF", "inverse": "X1",
                   "zero": [{"op": "open"}], "nonzero": [{"op": "identity", "cofactors": {"nonzero:hF": "1"},
                                                          "target": "hF*X1 - 1"}]}]
    c = case("split_inverse_in_use")
    c["ring"]["vars"] += ["i1"]
    c["nonzero"] = {"hF": "i1"}
    c["steps"] = [{"op": "split", "kind": "zero_nonzero", "poly": "-hF", "inverse": "i1",
                   "zero": [{"op": "open"}], "nonzero": [{"op": "unit", "cofactors": {"nonzero:hF": "-1/2",
                                                                                      "nonzero:-hF": "-1/2"}}]}]
    c = case("define_an_inverse_symbol")
    c["ring"]["vars"] += ["i1"]
    c["nonzero"] = {"hF": "i1"}
    c["steps"] = [{"op": "define", "var": "i1", "expr": "0"},
                  {"op": "unit", "cofactors": {"nonzero:hF": "-1", "def:i1": "hF"}}]
    c = case("field_check_not_a_field_residual")
    c["chart"]["field_check"] = ["D(t) - D_t", "D(c) - D_c", "D(d) - D_d", "D(u) - D_u + 0*a"]
    c["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 + a1 - hF"}]
    st = json.loads((certdir / "static_M148_prop2.json").read_text())
    st["input"]["dir"] = str((certdir / st["input"]["dir"]).resolve())
    c = copy.deepcopy(st)
    c["chart"]["substitution"]["v"] = "(s+m)/2"          # u = v: not a change of coordinates
    out.append(("static_substitution_not_invertible", c))
    c = copy.deepcopy(st)
    c["residuals"][0]["expr"] = "R3_H04/R3_H04"          # the constant 1 written with a row
    out.append(("residual_divided_by_row", c))
    # the referee's nine probes of the addendum (review/exploits2.py; probes 1-6 passed the checker of ae8a770)
    FC = ["D(c) - D_c", "D(d) - D_d", "D(u) - D_u"]
    qw = (Path(__file__).resolve().parent.parent / "M152" / "review" / "exploits2_qwrong.txt").read_text().strip()
    c = case("p1_vacuous_coverage_zero_multiplier")
    c["chart"]["define"] = [[n, ("0" if n == "u" else e)] for n, e in c["chart"]["define"]]
    c["chart"]["field_check"] = ["D(t) - D_t", "D(d) - D_d"]
    c["residuals"] += [{"name": "Zc", "expr": "0*(D(c) - D_c)", "orders": [0, 0]},
                       {"name": "Zu", "expr": "0*(D(u) - D_u)", "orders": [0, 0]},
                       {"name": "Ze", "expr": "0*(D(e) - D_e)", "orders": [0, 0]}]
    c["residuals"] = [r for r in c["residuals"] if r["name"] != "Q"]
    c["steps"] = [{"op": "expect", "eq": "Dv[0]", "value": qw},
                  {"op": "identity", "cofactors": {"Dv[0]": "1"}, "target": qw}]
    c = case("p2_vacuous_coverage_low_order")
    c["chart"]["define"] = [[n, ("0" if n == "u" else e)] for n, e in c["chart"]["define"]]
    c["chart"]["field_check"] = ["D(t) - D_t", "D(d) - D_d"]
    c["residuals"] += [{"name": "Zc", "expr": "D(c) - D_c", "orders": [-3, -3]},
                       {"name": "Zu", "expr": "c^3*d^3*t^4*(D(u) - D_u)", "orders": [-3, -3]},
                       {"name": "Ze", "expr": "c^4*d^4*t^6*(D(e) - D_e)", "orders": [-3, -3]}]
    c["residuals"] = [r for r in c["residuals"] if r["name"] != "Q"]
    c["steps"] = [{"op": "expect", "eq": "Dv[0]", "value": qw},
                  {"op": "identity", "cofactors": {"Dv[0]": "1"}, "target": qw}]
    c = case("p3_wrong_DT_field_residual_demoted")
    c["chart"]["D_uniformizer"] = "T*(c + d)"
    c["chart"]["field_check"] = FC
    c["residuals"].append({"name": "Dt", "expr": "D(t) - D_t", "orders": [1, 1]})
    c["steps"] = [{"op": "identity", "cofactors": {"Dt[1]": "1"}, "target": "2*a0 - c0 - d0"}]
    c = case("p4_wrong_coefficient_derivation")
    c["chart"]["coefficient_derivation"]["a0"] = "a1 + 1"
    c["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 + a1 + 1 - hF"}]
    c = case("p5_zero_hypothesis")
    c["ring"]["vars"] += ["i1"]
    c["nonzero"] = {"hF - hF": "i1"}
    c["steps"] = [{"op": "unit", "cofactors": {"nonzero:hF - hF": "-1"}}]
    c = case("p6_fix_constants_hF_0")
    c["chart"]["fix_constants"] = {"hF": "0"}
    c["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 + a1"}]
    c = case("p7_inverse_pair_on_chart_symbol")
    c["chart"]["inverse_pairs"] = c["chart"]["inverse_pairs"] + [["hF", "a1"]]
    c["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "0"}, "target": "hF*a1 - 1"}]
    c = case("p8_inverse_pair_hidden_hypothesis")
    c["ring"]["vars"] += ["ihF"]
    c["chart"]["inverse_pairs"] = c["chart"]["inverse_pairs"] + [["hF", "ihF"]]
    c["residuals"].append({"name": "Dah", "expr": "hF*(D(a) - D_a)", "orders": [0, 0]})
    c["steps"] = [{"op": "identity", "cofactors": {"Dah[0]": "ihF"}, "target": "a0^2 + a1 - hF"}]
    c = case("p9_residual_divided_by_relation")
    c["residuals"].append({"name": "Bad", "expr": "(D(a) - D_a)/(a0^2 + a1 - hF)", "orders": [0, 0]})
    c["steps"] = [{"op": "unit", "cofactors": {"Bad[0]": "1"}}]
    # probes 1-2 with a correct chart (they must FAIL by the coverage rule itself, not by the field-check rule)
    c = case("p1b_coverage_of_e_by_zero_multiplier")
    c["residuals"] = [r for r in c["residuals"] if r["name"] != "Q"] + [
        {"name": "Ze", "expr": "0*(D(e) - D_e)", "orders": [0, 0]}]
    c["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 + a1 - hF"}]
    c = case("p2b_coverage_of_e_below_valuation")
    c["residuals"] = [r for r in c["residuals"] if r["name"] != "Q"] + [
        {"name": "Ze", "expr": "c^4*d^4*t^6*(D(e) - D_e)", "orders": [-3, -3]}]
    c["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 + a1 - hF"}]
    c = case("p2c_coverage_of_e_by_a_term_above_the_range")   # found in my self-probe: the e-term starts above the range
    c["residuals"] = [r for r in c["residuals"] if r["name"] != "Q"] + [
        {"name": "Ze", "expr": "D(a) - D_a + c^4*d^4*t^11*(D(e) - D_e)", "orders": [0, 0]}]
    c["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "1"}, "target": "a0^2 + a1 - hF"}]
    # my own probes of the Laurent (curve) chart header, from cert/curve_ii_alt2.json (each fails in the header)
    cv = json.loads((certdir / "curve_ii_alt2.json").read_text())
    cv["input"]["dir"] = str((certdir / cv["input"]["dir"]).resolve())
    c = copy.deepcopy(cv)
    c["chart"]["series"]["x"]["tail"] = "exact"          # x a polynomial in p: a silent restriction
    out.append(("laurent_exact_series", c))
    c = copy.deepcopy(cv)
    c["chart"]["inverse_pairs"] = [["x0", "ix0"]]          # x0 != 0 assumed, no R(iii) guard in a Laurent chart
    out.append(("laurent_inverse_pair", c))
    c = copy.deepcopy(cv)
    c["chart"]["define"] = [["dl", "0"]] + c["chart"]["define"]   # a hidden dl = 0 in the chart definitions
    out.append(("laurent_define_shadows_constant", c))
    c = copy.deepcopy(cv)
    c["chart"]["canonical_in_definitions"] = ["A", "R0_Xi"]
    out.append(("laurent_row_in_definitions", c))
    c = copy.deepcopy(cv)
    c["chart"]["field_check"] = ["D(t) - D_t", "D(c) - D_c", "D(d) - D_d"]
    c["residuals"].append({"name": "Du", "expr": "D(u) - D_u", "orders": [-3, 4]})
    out.append(("laurent_field_check_demoted", c))
    # a rule probe (not a false proof): an inverse symbol in an equation, with a dilation weight other than
    # -wt(hypothesis), before the dilation a = 1
    p3 = json.loads((certdir / "static_M148_prop3_side1_w1.json").read_text())
    p3["input"]["dir"] = str((certdir / p3["input"]["dir"]).resolve())
    i = next(k for k, x in enumerate(p3["steps"]) if x["op"] == "normalize")
    p3["steps"].insert(i, {"op": "lincomb", "name": "Z", "terms": [["X", "ia"]]})
    p3["steps"][i + 1]["weights"] = dict(p3["steps"][i + 1].get("weights", {}), ia=0)
    out.append(("inverse_weight_in_dilation", p3))
    # X93's pivot counterexample (swarm/X93/review/pivot_demo.py) as a certificate (M172): on x*y = 1, x != 0, y != 0
    # it claims y - 1 = 0 (false at x = 1/2, y = 2); the zero branch pins ix by ix - y = 0, then pivots x*y - 1 on x
    # with unit y, which turns x != 0 into 1 != 0 while keeping ix
    c = case("pivot_unit_changes_pinned_hypothesis")
    c["ring"]["vars"] += ["x", "y", "ix", "iy", "j"]
    c["nonzero"] = {"y": "iy"}
    c["steps"] = [
        {"op": "keep", "eqs": []},
        {"op": "define", "var": "x", "unit": "y", "expr": "1"},
        {"op": "split", "kind": "zero_nonzero", "poly": "x", "inverse": "ix",
         "zero": [{"op": "unit", "cofactors": {"def:x": "-1", "[x=0]": "y"}}],
         "nonzero": [{"op": "split", "kind": "zero_nonzero", "poly": "ix - y", "inverse": "j",
                      "zero": [{"op": "pivot", "eq": "def:x", "var": "x", "unit": "y"},
                               {"op": "identity", "cofactors": {"nonzero:x": "1", "[ix - y=0]": "-1"},
                                "target": "y - 1"}],
                      "nonzero": [{"op": "unit", "cofactors": {"nonzero:x": "ix*j - 1", "def:x": "-ix*j",
                                                               "nonzero:ix - y": "-x*ix"}}]}]}]
    return out


def main(argv):
    certs = [a for a in argv if a.endswith(".json") and not a.startswith("--")]
    incomplete = {Path(a.split("=", 1)[1]).name for a in argv if a.startswith("--incomplete=")}
    rows = [a for a in argv if ":" in a and not a.endswith(".json") and not a.startswith("--")]
    ok = True
    tmp = Path(tempfile.mkdtemp(prefix="m152ctl"))
    for i, path in enumerate(certs):
        path = Path(path).resolve()
        cert = json.loads(path.read_text())
        status, line = run([str(path)])
        expected = "INCOMPLETE" if path.name in incomplete else "PASS"
        good = status == expected
        print(f"{path.name}: as is -> {status}: {line[:110]}  [{'ok' if good else 'WRONG: must be ' + expected}]",
              flush=True)
        ok &= good
        row = rows[i] if i < len(rows) else "R1_W12:t^3*c*d*a"
        status, line = run(["--mutate-row", row, str(path)])
        good = status == "FAIL"
        print(f"{path.name}: row {row} -> {status}: {line[:110]}  [{'ok' if good else 'WRONG: must fail'}]",
              flush=True)
        ok &= good
        for j, (c2, what) in enumerate(perturbations(cert)):
            c2["input"]["dir"] = str((path.parent / cert["input"]["dir"]).resolve())

            def absolutize(steps):
                for st in steps:
                    if st.get("op") in ("unit", "identity") and isinstance(st.get("cofactors"), str):
                        st["cofactors"] = str((path.parent / st["cofactors"]).resolve())
                    for key in ("zero", "nonzero", "one"):
                        if key in st:
                            absolutize(st[key])
            absolutize(c2["steps"])
            p2 = tmp / f"perturbed{j}_{path.name}"
            p2.write_text(json.dumps(c2))
            status, line = run([str(p2)])
            good = status == "FAIL"
            print(f"{path.name}: certificate ({what}) -> {status}: {line[:110]}  "
                  f"[{'ok' if good else 'WRONG: must fail'}]", flush=True)
            ok &= good
    if "--exploits" in argv:
        certdir = HERE.parent / "M152" / "cert"   # M155: the exploits are built from M152's certificates
        for name, c in exploits(certdir):
            p2 = tmp / f"exploit_{name}.json"
            p2.write_text(json.dumps(c))
            status, line = run([str(p2)])
            good = status == "FAIL" and line.startswith("FAIL")
            print(f"exploit {name}: {status}: {line[:150]}  [{'ok' if good else 'WRONG: must fail'}]", flush=True)
            ok &= good
    print("CONTROLS OK" if ok else "CONTROLS FAILED", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
