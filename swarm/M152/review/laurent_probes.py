"""M152 referee, second addendum: probes of the final check.py (commit 97b20ed) on the Laurent chart of
cert/curve_ii_alt2.json.  The chart header and the residuals are computed with check.py's own classes (imported, not
copied); the steps are not run.  For each perturbed chart the script reports whether the header is accepted (field
checks, coverage, chart rules) and which declared residual coefficients differ from the unperturbed chart.
Case "a_equals_c" also writes a full certificate whose one identity "proves" Da[0] = 0 under the wrong normal form
a = c, and runs check.py on it.
Usage: python laurent_probes.py CHECK_PY CERT_DIR OUTDIR [case ...]"""
import copy, importlib.util, json, subprocess, sys, time
from pathlib import Path

check_py, certdir, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
spec = importlib.util.spec_from_file_location("m152check", check_py)
ck = importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
base = json.loads((certdir / "curve_ii_alt2.json").read_text())
base["input"]["dir"] = str((certdir / base["input"]["dir"]).resolve())


def header(cert):
    """chart, field checks, residuals and the coverage rules, as in Checker.run, without the steps"""
    p = out / "hdr.json"; p.write_text(json.dumps(cert))
    c = ck.Checker(str(p)); c.say = lambda *a: None
    c.load_inputs(); c.make_ring(); chart = cert["chart"]; c.chart_laurent(chart)
    checked, prec = set(), {}
    for chk in chart.get("field_check", []):
        toks = ck.field_tokens(ck.tokenize(chk)); ck.need(len(toks) == 1 and toks[0][0] == "res", "field check form")
        checked.add(toks[0][1]); s = ck.Expr(chk, c.look_res, c.Dfun).run()
        ck.need(not s.c, f"field equation {chk} has a nonzero coefficient below precision {s.pr}")
        prec[toks[0][1]] = s.pr
    eqs = c.residuals()
    ck.need(c.given_D <= checked, f"D(y) - D_y for y in {sorted(c.given_D - checked)} must be field checks")
    ck.need(not (set(ck.COORDS) - checked - c.field_residuals), "coverage")
    return prec, eqs


def defs(cert, f):
    cert["chart"]["define"] = f(cert["chart"]["define"]); return cert


t0 = time.time(); bprec, beqs = header(copy.deepcopy(base))
print(f"base: field checks verified through p^(pr-1), pr = {bprec}; {len(beqs)} declared coefficients "
      f"({time.time()-t0:.0f} s)")
cases = {}
for K in (9, 10, 11, 12, 14):
    cases[f"t_error_p{K}"] = (f"t = -p^2/4 + p^{K} (a wrong ramification; D(t) - D_t is off by (K-2) p^(K-1) V)",
                              lambda d, K=K: [[n, (f"-1/4*p^2 + p^{K}" if n == "t" else e)] for n, e in d])
for K in (7, 8, 9, 10):
    cases[f"u_error_p{K}"] = (f"u = D(c)/c - sigma + p^{K} (wrong; D(c) - D_c is off by c p^{K})",
                              lambda d, K=K: [[n, (f"D(c)/c - sigma + p^{K}" if n == "u" else e)] for n, e in d])
for K in (7, 8):
    cases[f"c_error_p{K}"] = (f"c = (V/p + x + w)/2 + p^{K} (wrong; D(t) - D_t is off at p^{K+2})",
                              lambda d, K=K: [[n, (f"(V/p + x + w)/2 + p^{K}" if n == "c" else e)] for n, e in d])
cases["w_equals_x"] = ("c = (V/p + x + x)/2, d = (V/p + x - x)/2: the series w replaced by x (a restriction d = V/(2p) of "
                       "the place, not a numeric coefficient)",
                       lambda d: [[n, {"c": "(V/p + x + x)/2", "d": "(V/p + x - x)/2"}.get(n, e)] for n, e in d])
cases["alias_correct"] = ("cc = c defined after c, u = D(cc)/cc - sigma (the scan for D(y) misses the alias)",
                          lambda d: [x for n, e in d for x in ([[n, e], ["cc", "c"]] if n == "c" else
                                     [[n, "D(cc)/cc - sigma" if n == "u" else e]])])
cases["alias_wrong_u"] = ("as alias_correct, but u = D(cc)/cc - sigma + 1 (wrong)",
                          lambda d: [x for n, e in d for x in ([[n, e], ["cc", "c"]] if n == "c" else
                                     [[n, "D(cc)/cc - sigma + 1" if n == "u" else e]])])
cases["a_equals_c"] = ("a = c instead of a = x - dl*t/2 (a wrong normal form: a restriction of the place)",
                       lambda d: [[n, ("c" if n == "a" else e)] for n, e in d])

only = sys.argv[4:]
for name, (what, f) in cases.items():
    if only and name not in only:
        continue
    cert = defs(copy.deepcopy(base), f)
    t0 = time.time()
    try:
        prec, eqs = header(cert)
        diff = sorted(k for k in beqs if eqs.get(k) != beqs[k])
        print(f"{name}: {what}\n    header ACCEPTED; field checks pr = {prec}; declared coefficients that differ from "
              f"the base: {len(diff)} {diff[:12]} ({time.time()-t0:.0f} s)")
        if name == "a_equals_c":
            cert["steps"] = [{"op": "identity", "cofactors": {"Da[0]": "1"}, "target": str(eqs["Da[0]"]),
                              "conclusion": "a false relation, from the wrong normal form a = c"}]
            p = out / "laurent_a_equals_c.json"; p.write_text(json.dumps(cert))
            r = subprocess.run([sys.executable, str(check_py), str(p)], capture_output=True, text=True)
            tail = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(("PASS", "FAIL"))]
            print(f"    full certificate with identity Da[0] = {str(eqs['Da[0]'])[:80]}...: exit {r.returncode}: "
                  f"{tail[-1][:200] if tail else '?'}")
    except ck.CheckError as e:
        print(f"{name}: {what}\n    header REJECTED: {e} ({time.time()-t0:.0f} s)")
