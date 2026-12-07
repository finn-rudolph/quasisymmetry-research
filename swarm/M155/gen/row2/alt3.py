#!/usr/bin/env python3
"""M155 row 2: [c398917b] alternative 3 (X75 alt3.md) = pole type (iii) of [58f63063] in the canonical chart.

Dictionary ((R1) of statements/N_proof_nodes.md): t = 1/k, a = g/K, b = a + dl t = gbar/Kbar, x = (a+b)/2 = a + dl t/2,
l = Dk/k = -Dt/t = 2(a-c-d) + dl t, beta = k(a-b)/2 = -dl/2, i tau = -sigma/2, sigma = dl t + 2(c-d).
Type (iii): x has a pole, T = k/x^2 and S = (i tau/x)^2 finite, l/x -> -2.  Chart: p = t^(1/2) (Hensel), t = p^2,
x = X/p, l = M/p, w = c - d = Wt/p with X, M, Wt in C[[p^(1/N)]]; D(t) = -l t gives D(p) = -M/2 (D_shift -1).
T = 1/X0^2, z = lim i tau/x = -W0/X0, S = W0^2/X0^2, l/x -> M0/X0."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import alt1  # noqa: E402
from alt1 import jets, CONST, LANE, residual_specs, dump_open  # noqa: E402

CASE = ("[58f63063] (X73's pole table, alternative 3; input, not regenerated) gives at a type-(iii) pole of a "
        "D-invariant curve: x = a + dl t/2 has a pole, T = k/x^2 = 1/(t x^2) and S = (i tau/x)^2 are finite, "
        "T != 0, l/x -> -2 (l = -Dt/t). Puiseux normal form: p = t^(1/2) (Hensel), x = X/p, l = M/p, w = c - d = Wt/p, "
        "X, M, Wt in C[[p^(1/N)]], X(0) = X0 != 0 (T = 1/X0^2), M(0) = M0, Wt(0) = W0 (S = W0^2/X0^2); "
        "D(t) = -l t, so D(p) = -M/2.")


def chart(fe, N=0, lead=("X0", "M0", "W0"), coeffs=None):
    if fe:
        series = {"X": {"jets": jets("XJ"), "leading": lead[0]}, "M": {"jets": jets("MJ"), "leading": lead[1]},
                  "Wt": {"jets": jets("YJ"), "leading": lead[2]}}
    else:
        series = coeffs
    ch = {"kind": "first_exponent" if fe else "laurent", "jets": "twisted", "uniformizer": "p",
          "ramification": "t = p^2 (p = t^(1/2) chosen by Hensel; X, M, Wt Puiseux series in p, clause E)",
          "D_form": "D(t) = -l t with l = M/p, so D(p) = -M/2 (D = p^(-1) (-M/2) theta)",
          "series": series, "D_uniformizer": "-M/2",
          "define": [["t", "p^2"], ["x", "X/p"], ["l", "M/p"], ["w", "Wt/p"], ["c", "(x - l/2 + w)/2"],
                     ["d", "(x - l/2 - w)/2"], ["a", "x - dl*t/2"]],
          "field_check": ["D(t) - D_t", "D(c) - D_c", "D(d) - D_d"]}
    if fe:
        ch["D_shift"] = -1
        ch["exponent"] = "rho"
        ch["amplitudes"] = {"X": "AA", "M": "UU", "Wt": "WW"}
    else:
        ch["D_shift"] = -1
    return ch


def fe_header(lead=("X0", "M0", "W0"), extra_vars=(), nonzero=None):
    cert = alt1.header("2", 0, True, [])
    syms = [s for s in lead if not s.lstrip("-").replace("/", "").isdigit()]
    cert["ring"]["vars"] = jets("XJ") + jets("MJ") + jets("YJ") + syms + ["AA", "UU", "WW", "rho"] + CONST + \
        ["idl"] + list(extra_vars)
    cert["nonzero"] = {"dl": "idl"}
    if nonzero:
        cert["nonzero"].update(nonzero)
    cert["chart"] = chart(True, lead=lead)
    cert["id"] = "c398917b/alt3/first-exponent"
    cert["node"] = "c398917b, h_F != 0 part: X75 alternative 3 (= pole type (iii) of [58f63063])"
    cert["stratum"] = "a type-(iii) place of a D-invariant curve; the first exponent of X, M, Wt outside the semigroup"
    cert["case_split"] = CASE + " This certificate: the first-exponent step (clause P with D_shift -1)."
    cert["lemma_clause"] = "E, T, P (D(p) = p^(1+k) Phi, k = -1)"
    cert["residuals"] = residual_specs(lambda n: [0, 0])
    return cert


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "explore":
        cert = fe_header(nonzero={"X0": "iX0"}, extra_vars=["iX0"])
        orders = alt1.find_orders(cert)
        print("orders", orders)
        d = dump_open(cert, [])
        (LANE / "work" / "row2" / "fe_explore.json").write_text(json.dumps(d))
        for n, f in d["eqs"].items():
            if not n.endswith("[rho]"):
                print(n, len(f), f[:400])

AVOID = {"AA", "UU", "WW", "rho", "dl", "idl", "X0", "W0", "iX0", "M0"} | set(jets("XJ") + jets("MJ") + jets("YJ"))


def base_steps(cert):
    """Da[-2] = X0 (X0 + M0/2): divide by X0 (hypothesis), pivot M0 (M0 = -2 X0, X73's l/x -> -2), unit pivots"""
    S = True
    steps = [{"op": "divide", "eq": "Da[-2]", "by_nonzero": [["X0", 1]]},
             {"op": "pivot", "eq": "Da[-2]", "var": "M0", "strip_units": S},
             # C3: 5/2 X0^2 - 5/8 W0^2 + omF/16 (X73: T omF = 10 S - 40)
             {"op": "pivot", "eq": "C3[-2]", "var": "omF", "strip_units": S},
             # R0: omF omG + 2 lFG (X73: 2 lFG + omF omG = 0)
             {"op": "pivot", "eq": "R0_Xi[-3]", "var": "lFG", "strip_units": S},
             # R3: omF omG^2 + 2 omG lFG + 3 omF lGG + 3 mFGG (X73)
             {"op": "pivot", "eq": "R3_H04[-4]", "var": "mFGG", "strip_units": S},
             # the sum of the mixed cubic rows contains mGGG with coefficient -2 X0 dl (after stripping X0^2)
             {"op": "lincomb", "name": "R12sum", "terms": [["R1_W12[-3]", "1"], ["R2_W21[-3]", "1"]]},
             {"op": "pivot", "eq": "R12sum", "var": "mGGG", "unit": "X0*dl", "strip_units": S},
             {"op": "drop_zero"}]
    return steps


if __name__ == "__main__" and sys.argv[1] == "explore2":
    from qslib.singular import run, emit
    cert = fe_header(nonzero={"X0": "iX0"}, extra_vars=["iX0"])
    orders = alt1.find_orders(cert)
    cert["residuals"] = residual_specs(lambda n: [orders.get(n, 0)] * 2)
    steps = base_steps(cert)
    d = dump_open(cert, steps)
    (LANE / "work" / "row2" / "fe_after_pivots.json").write_text(json.dumps({"cert": cert, "steps": steps, "d": d}))
    lead = {n: f for n, f in d["eqs"].items() if not n.endswith("[rho]") and f != "0"}
    used = [v for v in d["vars"] if any(v in f for f in lead.values())]
    body = "ring r = 0, (" + ",".join(used + ["iX0"] if "iX0" not in used else used) + "), dp;\n"
    for i, (n, f) in enumerate(lead.items()):
        body += f"poly p{i} = {f};\nprint(\"FAC {n} \" + string(factorize(p{i})));\n"
    gens = list(lead.values()) + ["X0*iX0 - 1"]
    body += "ideal I = " + ",".join(gens) + ";\n"
    keep = ["X0", "W0"]
    el = [v for v in used + ["iX0"] if v not in keep]
    body += f"ideal E = eliminate(I, {'*'.join(el)});\n" + emit("E", "E") + "\n"
    body += "int i; for (i = 1; i <= size(E); i++) { print(\"EF \" + string(factorize(E[i]))); }\n"
    r = run(body, timeout=600, max_rss_gb=1.2)
    print(r.ok, r.reason)
    for line in r.output.splitlines():
        if line.startswith("FAC") or line.startswith("EF"):
            print(line[:700])
    print("E =", r.values.get("E", "")[:1500])

ROWS_FE = [f"{n}[rho]" for n in alt1.ROWN + ["C3", "Cv", "W11", "Da"]]


def fe_steps():
    cert = fe_header(nonzero={"X0": "iX0"}, extra_vars=["iX0"])
    orders = alt1.find_orders(cert)
    cert["residuals"] = residual_specs(lambda n: [orders.get(n, 0)] * 2)
    steps = base_steps(cert)
    d = dump_open(cert, steps)
    rows = [n for n in ROWS_FE if n in d["eqs"] and d["eqs"][n] != "0"]
    steps.append({"op": "minors", "rows": rows, "amplitudes": ["AA", "UU", "WW"], "prefix": "M"})
    d = dump_open(cert, steps)
    return cert, steps, d, rows


if __name__ == "__main__" and sys.argv[1] == "fe_dump":
    cert, steps, d, rows = fe_steps()
    (LANE / "work" / "row2" / "fe_steps.json").write_text(json.dumps({"cert": cert, "steps": steps}))
    (LANE / "work" / "row2" / "fe_all.json").write_text(json.dumps(d))
    print("rows", list(enumerate(rows)))
    for n in rows:
        pass
    print(len(d["eqs"]), "equations")

LO = {"R0_Xi": -3, "R1_W12": -3, "R2_W21": -3, "R3_H04": -4, "R4_H13": -4, "R5_H22": -4, "R6_H31": -4, "R7_H40": -4,
      "C3": -2, "Cv": -2, "W11": -3, "Da": -2}


def finite(N, hi, closing=None, tag="", extra_nonzero=None, case=""):
    import importlib
    sys.path.insert(0, str(LANE))
    ck = importlib.import_module("check")
    ev = [] if closing is None else json.loads(Path(closing).read_text()).get("vars_extra", [])
    coeffs = {"X": {"val": 0, "coeffs": ["X0"] + [f"X{i}" for i in range(1, N + 1)]},
              "M": {"val": 0, "coeffs": ["M0"] + [f"M{i}" for i in range(1, N + 1)]},
              "Wt": {"val": 0, "coeffs": ["W0"] + [f"W{i}" for i in range(1, N + 1)]}}
    cert = alt1.header("2", 0, False, [])
    cert["ring"]["vars"] = [f"{s}{i}" for s in "XMW" for i in range(0, N + 1)] + CONST + ["idl", "iX0"] + ev
    cert["nonzero"] = {"dl": "idl", "X0": "iX0"}
    if extra_nonzero:
        cert["nonzero"].update(extra_nonzero)
        cert["ring"]["vars"] += [v for v in extra_nonzero.values() if v not in cert["ring"]["vars"]]
    cert["chart"] = chart(False, coeffs=coeffs)
    cert["chart"]["ramification"] = ("t = p^2, p = t^(1/2) chosen by Hensel; alt3_first_exponent.json shows that X, M, Wt "
                                     "have only integral exponents in p, so p is a uniformizer (nu(p) = 1, nu(t) = 2)")
    cert["id"] = "c398917b/alt3/finite" + tag
    cert["node"] = "c398917b, h_F != 0 part: X75 alternative 3 (= pole type (iii) of [58f63063])"
    cert["stratum"] = ("a type-(iii) place of a D-invariant curve (X75 alternative 3); X, M, Wt power series in "
                       "p = t^(1/2)" + case)
    cert["case_split"] = (CASE + " Integral exponents in p: alt3_first_exponent.json (PASS, all residues). This "
                          f"certificate: coefficients of the residuals through p^{hi} (each through its precision if "
                          "lower); unit ideal" + case + ".")
    cert["lemma_clause"] = "E, T, C"
    his = {}
    for _ in range(40):
        cert["residuals"] = residual_specs(lambda n: [LO[n], his.get(n, hi)])
        try:
            d = dump_open(cert, [])
            break
        except ck.CheckError as e:
            msg = str(e)
            if "precision only" not in msg:
                raise
            his[msg.split(":")[0]] = int(msg.split("precision only ")[1].split(" ")[0]) - 1
    print("orders:", {r["name"]: r["orders"] for r in cert["residuals"]})
    if closing is None:
        out = LANE / "work" / "row2" / f"fin_N{N}{tag}_eqs.json"
        out.write_text(json.dumps(d))
        print(f"wrote {out.name}: {len(d['eqs'])} equations, {sum(map(len, d['eqs'].values()))} chars")
        return
    cert["steps"] = json.loads(Path(closing).read_text())["steps"]
    out = LANE / "cert" / f"alt3_finite{tag}.json"
    out.write_text(json.dumps(cert, indent=1))
    print(f"wrote {out.name} ({out.stat().st_size} bytes)")


if __name__ == "__main__" and sys.argv[1] == "finite":
    cl = [a[8:] for a in sys.argv[4:] if a.startswith("closing=")]
    tg = [a[4:] for a in sys.argv[4:] if a.startswith("tag=")]
    finite(int(sys.argv[2]), int(sys.argv[3]), closing=cl[0] if cl else None, tag=tg[0] if tg else "")
