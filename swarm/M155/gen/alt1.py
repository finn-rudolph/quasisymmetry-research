"""M155 generator: certificates for [c398917b] alternative 1 (pole type (i) of [58f63063]), bounded spin R = 1, 2,
in the canonical chart with twisted jets (format M155/1).

  fe R      first-exponent certificate (clause P): leading equations, unit pivots, minors of the first variation,
            elimination to g(rho) and a Singular lift of g (exact over Q); writes cert/alt1_R<R>_first_exponent.json
  finite R N [closing.json]
            the finite test (integral exponents, coefficients through t^N); with a closing file (steps from
            gen/closing/) writes cert/alt1_R<R>_finite.json, else an open certificate and the dumped equations

The generator calls the checker in-process only to obtain the equations of an open branch (M155_DUMP); every datum
it writes is re-verified by the checker.  The chart computations are cross-checked separately against the brief
writer's engine (brief/curve_i.py, own series code): gen/compare_brief.py.
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
ROOT = LANE.parents[1]
ROWS = ROOT / "swarm" / "M146" / "attach" / "rows"
sys.path.insert(0, str(ROOT))
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
ROWN = ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]
CLEAR = {"R0_Xi": 0, "R1_W12": 1, "R2_W21": 2, "R3_H04": 0, "R4_H13": 1, "R5_H22": 2, "R6_H31": 3, "R7_H40": 4}


def sha(p):
    import hashlib
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def residual_specs(orders):
    """orders(name) -> [lo, hi]"""
    out = []
    for r in ROWN:
        out.append({"name": r, "basic": r, "clear": [0, 0, CLEAR[r]], "scale": "1", "orders": orders(r)})
    out.append({"name": "C3", "basic": "D(u) - D_u", "clear": [1, 1, 1], "scale": "-1", "orders": orders("C3")})
    out.append({"name": "Cv", "basic": "D(v) - D_v", "clear": [1, 1, 1], "scale": "-1", "orders": orders("Cv")})
    out.append({"name": "W11", "basic": "D(e) - D_e", "clear": [2, 2, 2], "scale": "1", "orders": orders("W11")})
    out.append({"name": "Da", "basic": "D(a) - D_a", "clear": [0, 0, 0], "scale": "1", "orders": orders("Da")})
    return out


CASE = ("[58f63063] (X73's pole table; input, not regenerated) gives at a type-(i) pole of a D-invariant curve: "
        "nu(t) > 0, x and l = 2(a-c-d)+dl t bounded with limits X and R X, w = c - d bounded (bounded spin); "
        "h_F != 0 gives X^2 = h_F != 0 (Da at t^0), and the dilation of (R2) normalizes X = 1 (hand). The spin values "
        "R = 1, 2 are from the table (input). Puiseux series in t (x, l, w in C[[t^(1/N)]]); D = -l t d/dt.")


NJ = 8


def jets(pref):
    return [f"{pref}{j}" for j in range(NJ)]


def chart_sqrt(R, N, fe, den=1, zero=()):
    """square-root spin: t = p^2, w = Wt/p with Wt(0) = W != 0; with den > 1 the uniformizer is q = p^(1/den),
    t = q^(2 den), w = Wt/q^den (coefficients of the exponents in `zero` set to 0)"""
    e = den
    if fe:
        series = {"x": {"jets": jets("X"), "leading": "1"}, "l": {"jets": jets("L"), "leading": str(R)},
                  "Wt": {"jets": jets("Y"), "leading": "W"}}
    else:
        def co(pref, first, i0=1):
            return [first] + [("0" if i in zero else f"{pref}{i}") for i in range(i0, N + 1)]
        series = {"x": {"val": 0, "coeffs": co("x", "1")}, "l": {"val": 0, "coeffs": co("l", str(R))},
                  "Wt": {"val": 0, "coeffs": co("W", "W0")}}
    ch = {"kind": "first_exponent" if fe else "laurent", "jets": "twisted", "uniformizer": "q",
          "ramification": f"t = q^{2*e} (nu(t) = {2*e}; q chosen by Hensel, residue field C)",
          "D_form": f"D(t) = -l t, so D(q) = -l q/{2*e}; l(0) = R (spin), x(0) = 1 (dilation); w = c - d = Wt/q^{e}",
          "series": series, "D_uniformizer": f"-l*q/{2*e}",
          "define": [["t", f"q^{2*e}"], ["w", f"Wt/q^{e}"], ["c", "(x - l/2 + w)/2"], ["d", "(x - l/2 - w)/2"],
                     ["a", "x - dl*t/2"]],
          "field_check": ["D(t) - D_t", "D(c) - D_c", "D(d) - D_d"]}
    if fe:
        ch["exponent"] = "rho"
        ch["amplitudes"] = {"x": "AA", "l": "UU", "Wt": "WW"}
    return ch


def chart(R, N, fe):
    if fe:
        series = {"x": {"jets": jets("X"), "leading": "1"}, "l": {"jets": jets("L"), "leading": str(R)},
                  "w": {"jets": jets("Y"), "leading": "w0"}}
    else:
        series = {"x": {"val": 0, "coeffs": ["1"] + [f"x{i}" for i in range(1, N + 1)]},
                  "l": {"val": 0, "coeffs": [str(R)] + [f"l{i}" for i in range(1, N + 1)]},
                  "w": {"val": 0, "coeffs": [f"w{i}" for i in range(0, N + 1)]}}
    ch = {"kind": "first_exponent" if fe else "laurent", "jets": "twisted", "uniformizer": "p",
          "ramification": ("p = t: the first-exponent certificate shows that x, l, w have only integral exponents in t, "
                           "so t is a uniformizer (the value group of the curve's function field is generated by nu(t))"
                           if not fe else "p = t; x, l, w Puiseux series in t (any ramification, clause E)"),
          "D_form": "D(t) = -l t (l = -Dt/t), so D = -l p d/dp; l(0) = R (spin), x(0) = 1 (dilation)",
          "series": series, "D_uniformizer": "-l*p",
          "define": [["t", "p"], ["c", "(x - l/2 + w)/2"], ["d", "(x - l/2 - w)/2"], ["a", "x - dl*t/2"]],
          "field_check": ["D(t) - D_t", "D(c) - D_c", "D(d) - D_d"]}
    if fe:
        ch["exponent"] = "rho"
        ch["amplitudes"] = {"x": "AA", "l": "UU", "w": "WW"}
    return ch


def header(R, N, fe, extra_vars):
    if fe:
        vars_ = jets("X") + jets("L") + jets("Y") + ["w0", "AA", "UU", "WW", "rho"] + CONST + ["idl"]
    else:
        vars_ = [f"x{i}" for i in range(1, N + 1)] + [f"l{i}" for i in range(1, N + 1)] + \
                [f"w{i}" for i in range(0, N + 1)] + CONST + ["idl"]
    vars_ += [v for v in extra_vars if v not in vars_]
    cert = {
        "format": "M155/1",
        "id": f"c398917b/alt1/R{R}/" + ("first-exponent" if fe else f"finite-N{N}"),
        "node": "c398917b, h_F != 0 part: X75 alternative 1 (= pole type (i) of [58f63063]), bounded spin",
        "stratum": (f"a type-(i) place of a D-invariant curve with spin R = {R} (bounded spin), h_F != 0, dl != 0" +
                    ("; the first exponent of x, l, w outside the integers (if any)" if fe else
                     "; x, l, w power series in t (integral exponents)")),
        "case_split": CASE + (" This certificate: no first non-integral exponent rho > 0, so all exponents are "
                              "integers (clause P)." if fe else
                              f" This certificate: integral exponents (from alt1_R{R}_first_exponent.json), "
                              f"coefficients through t^{N}; unit ideal."),
        "lemma_clause": "E, T (twisted jets), P (first exponent outside Z, lemma_addendum.md)" if fe else "E, T, C",
        "input": {"dir": "../../M146/attach/rows", "sha256": {"field.txt": sha(ROWS / "field.txt"),
                                                            "rows_jet.txt": sha(ROWS / "rows_jet.txt")}},
        "ring": {"vars": vars_, "constants": CONST},
        "nonzero": {"dl": "idl"},
        "chart": chart(R, N, fe),
    }
    return cert


def dump_open(cert, steps):
    """run the checker in-process on cert with steps + [open], return the open branch's equations"""
    import importlib
    sys.path.insert(0, str(LANE))
    ck = importlib.import_module("check")
    c = dict(cert)
    c["steps"] = steps + [{"op": "open"}]
    tmp = LANE / "work" / f"_draft_{os.getpid()}.json"
    tmp.write_text(json.dumps(c))
    dmp = LANE / "work" / f"_dump_{os.getpid()}.json"
    ck.DUMP = str(dmp)
    try:
        ck.Checker(tmp).run()
    except ck.CheckError as e:
        if "open branch" not in str(e):
            raise
    finally:
        tmp.unlink()
    d = json.loads(dmp.read_text())
    dmp.unlink()
    return d


def choose_pivots(cert, steps, avoid, maxn=60):
    """greedy unit pivots: an equation linear in a variable with a rational coefficient, fewest terms"""
    from flint import fmpq_mpoly_ctx
    while len(steps) < maxn:
        d = dump_open(cert, steps)
        ctx = fmpq_mpoly_ctx.get(tuple(d["vars"]), "degrevlex")
        G = dict(zip(d["vars"], ctx.gens()))
        best = None
        for n, txt in d["eqs"].items():
            if n.endswith("[rho]") or txt == "0":
                continue
            f = ctx.from_dict({}) if txt == "0" else eval_poly(txt, ctx, G)
            for i, v in enumerate(d["vars"]):
                if v in avoid or f.degrees()[i] != 1:
                    continue
                sl = f.derivative(v)
                if sl.is_constant() and sl != 0:
                    key = (len(f), n)
                    if best is None or key < best[0]:
                        best = (key, n, v)
        if best is None:
            break
        steps.append({"op": "pivot", "eq": best[1], "var": best[2]})
        print(f"  pivot {best[1]} -> {best[2]} ({best[0][0]} terms)", flush=True)
    return steps


def eval_poly(txt, ctx, G):
    from flint import fmpq
    if txt == "0":
        return ctx.constant(0)
    import importlib
    sys.path.insert(0, str(LANE))
    ck = importlib.import_module("check")
    terms = ck.parse_poly_file_text(f"poly X = {txt};")["X"]
    names = ctx.names()
    idx = {v: i for i, v in enumerate(names)}
    out = {}
    for co, mono in terms:
        ex = [0] * len(names)
        for v, e in mono.items():
            ex[idx[v]] += e
        out[tuple(ex)] = out.get(tuple(ex), 0) + co
    return ctx.from_dict({k: fmpq(v.numerator, v.denominator) for k, v in out.items() if v != 0})


def singular_lift(gens, target, vars_, elim_vars):
    """exact: E = eliminate(gens, elim_vars); return (E[1], lift cofactors of target) via qslib.singular.run"""
    from qslib.singular import run, emit
    names = list(gens)
    body = "ring r = 0, (" + ",".join(vars_) + "), dp;\n"
    body += "ideal I = " + ",\n".join(gens[n] for n in names) + ";\n"
    if target is None:
        body += f"ideal E = eliminate(I, {'*'.join(elim_vars)});\n" + emit("elim", "E") + "\n"
        body += "poly g = E[1];\n"
    else:
        body += f"poly g = {target};\n"
    body += "matrix T = lift(I, g);\n" + emit("g", "g") + "\n"
    body += "int i; for (i = 1; i <= ncols(I); i++) { if (T[i,1] != 0) { print(\"COF \" + string(i) + \" \" + " \
            "string(T[i,1])); } }\n"
    body += "poly chk = 0; for (i = 1; i <= ncols(I); i++) { chk = chk + T[i,1]*I[i]; }\n"
    body += emit("check", "chk - g") + "\n"
    r = run(body, timeout=1200, max_rss_gb=2.0)
    if not r.ok:
        print(r.errors[-2000:], r.output[-2000:])
        sys.exit(3)
    cof = {}
    for line in r.output.splitlines():
        if line.startswith("COF "):
            _, i, txt = line.split(" ", 2)
            cof[names[int(i) - 1]] = txt
    return r.values, cof


def find_orders(cert):
    """the formal order of each residual (the checker reports it when the declared order differs)"""
    import importlib
    sys.path.insert(0, str(LANE))
    ck = importlib.import_module("check")
    orders = {}
    for _ in range(30):
        cert["residuals"] = residual_specs(lambda n: [orders.get(n, 0)] * 2)
        try:
            dump_open(cert, [])
            return orders
        except ck.CheckError as e:
            msg = str(e)
            if "formal order" not in msg or "declared" not in msg:
                raise
            orders[msg.split(":")[0]] = int(msg.split("formal order ")[1].split(",")[0])
    raise RuntimeError("orders")


def fe_cert(R):
    t0 = time.time()
    cert = header(R, 0, True, [])
    find_orders(cert)
    # unit pivots on the leading equations (never on amplitudes, rho, dl, idl)
    steps = choose_pivots(cert, [], avoid={"AA", "UU", "WW", "rho", "dl", "idl"} | set(jets("X") + jets("L") + jets("Y")))
    rows = [f"{n}[rho]" for n in ROWN + ["C3", "Cv", "W11", "Da"]]
    d = dump_open(cert, steps)
    rows = [n for n in rows if n in d["eqs"] and d["eqs"][n] != "0"]
    steps.append({"op": "minors", "rows": rows, "amplitudes": ["AA", "UU", "WW"], "prefix": "M"})
    d = dump_open(cert, steps)
    gens = {n: f for n, f in d["eqs"].items() if f != "0"}
    gens["nonzero:dl"] = "dl*idl - 1"
    elim = [v for v in d["vars"] if v != "rho"]
    vals, cof = singular_lift(gens, None, d["vars"], elim)
    g = vals["g"].strip()
    print(f"  g(rho) = {g}; lift: {sum(len(v) for v in cof.values())} characters over {len(cof)} generators",
          flush=True)
    assert vals["check"].strip() == "0"
    steps.append({"op": "exponent_identity", "target": g, "cofactors": cof,
                  "conclusion": "no first non-integral exponent: x, l, w are power series in t (clause P)"})
    cert["steps"] = steps
    out = LANE / "cert" / f"alt1_R{R}_first_exponent.json"
    out.write_text(json.dumps(cert, indent=1))
    print(f"wrote {out} ({out.stat().st_size} bytes, {time.time()-t0:.1f} s)")


def finite_cert(R, N, closing=None):
    cert = header(R, N, False, [] if closing is None else json.loads(Path(closing).read_text()).get("vars_extra", []))
    hi = N   # coefficients p^0..p^N (precision N+1)
    cert["residuals"] = residual_specs(lambda n: [0, hi])
    if closing is None:
        d = dump_open(cert, [])
        out = LANE / "work" / f"alt1_R{R}_N{N}_eqs.json"
        out.write_text(json.dumps(d))
        print(f"wrote {out}: {len(d['eqs'])} equations")
        return
    cl = json.loads(Path(closing).read_text())
    cert["steps"] = cl["steps"]
    out = LANE / "cert" / f"alt1_R{R}_finite.json"
    out.write_text(json.dumps(cert, indent=1))
    print(f"wrote {out} ({out.stat().st_size} bytes)")


def fe_sqrt_explore(R):
    """exploration: leading equations, pivots, minors for square-root spin; eliminate to (rho, W)"""
    cert = header(R, 0, True, ["W", "iW"])
    cert["ring"]["vars"] = jets("X") + jets("L") + jets("Y") + ["W", "AA", "UU", "WW", "rho"] + CONST + ["idl", "iW"]
    cert["nonzero"] = {"dl": "idl", "W": "iW"}
    cert["chart"] = chart_sqrt(R, 0, True)
    # formal orders: let the checker tell them (dump with orders from a first pass)
    cert["residuals"] = residual_specs(lambda n: [0, 0])
    return cert


def singular_elim_ideal(gens, vars_, keep):
    from qslib.singular import run, emit
    body = "ring r = 0, (" + ",".join(vars_) + "), dp;\n"
    body += "ideal I = " + ",\n".join(gens.values()) + ";\n"
    el = [v for v in vars_ if v not in keep]
    body += f"ideal E = eliminate(I, {'*'.join(el)});\n"
    body += f"ring r2 = 0, ({','.join(keep)}), dp; ideal E = imap(r, E); option(redSB); E = std(E);\n"
    body += emit("E", "E") + "\n"
    body += "int i; for (i = 1; i <= size(E); i++) { print(\"FAC \" + string(factorize(E[i]))); }\n"
    r = run(body, timeout=1500, max_rss_gb=2.0)
    if not r.ok:
        print(r.errors[-2000:], r.output[-2000:])
        sys.exit(3)
    print("E =", r.values["E"])
    for line in r.output.splitlines():
        if line.startswith("FAC"):
            print(line[:2000])


def fe_sqrt_steps(R, extra_nonzero=None):
    cert = fe_sqrt_explore(R)
    if extra_nonzero:
        cert["nonzero"].update(extra_nonzero)
    find_orders(cert)
    avoid = {"AA", "UU", "WW", "rho", "dl", "idl", "W", "iW"} | set(jets("X") + jets("L") + jets("Y"))
    if extra_nonzero:
        avoid |= set(extra_nonzero.values())
    steps = choose_pivots(cert, [], avoid=avoid)
    rows = [f"{n}[rho]" for n in ROWN + ["C3", "Cv", "W11", "Da"]]
    d = dump_open(cert, steps)
    rows = [n for n in rows if n in d["eqs"] and d["eqs"][n] != "0"]
    steps.append({"op": "minors", "rows": rows, "amplitudes": ["AA", "UU", "WW"], "prefix": "M"})
    d = dump_open(cert, steps)
    return cert, steps, d


def fe_sqrt_explore_elim(R):
    cert, steps, d = fe_sqrt_steps(R)
    gens = {n: f for n, f in d["eqs"].items() if f != "0"}
    gens["nonzero:dl"] = "dl*idl - 1"
    gens["nonzero:W"] = "W*iW - 1"
    print(len(gens), "generators")
    singular_elim_ideal(gens, d["vars"], ["rho", "W"])


def lift_branch(d, extra_gens, keep="rho", target=None):
    """eliminate to a polynomial g in rho over the open branch d (+ extra generators) and lift it"""
    gens = {n: f for n, f in d["eqs"].items() if f != "0"}
    for k, (h, iv) in d["nonzero"].items():
        gens[f"nonzero:{k}"] = f"({h})*{iv} - 1"
    gens.update(extra_gens)
    elim = [v for v in d["vars"] if v != keep]
    vals, cof = singular_lift(gens, target, d["vars"], elim)
    assert vals["check"].strip() == "0"
    return vals["g"].strip(), cof


def fe_sqrt_cert(R, split_poly=None, semigroup_zero=None, tag=""):
    """first-exponent certificate for square-root spin; optional split on split_poly (= 0: semigroup_zero)"""
    t0 = time.time()
    extra = {"W^2 - 1": "iW1"} if split_poly else None
    cert, steps, d = fe_sqrt_steps(R)
    cert["ring"]["vars"] += ["iW1"]
    cert["id"] = f"c398917b/alt1/R{R}/sqrt-spin/first-exponent"
    cert["stratum"] = (f"a type-(i) place of a D-invariant curve with square-root spin (w = c - d ~ W/t^(1/2), W != 0) "
                       f"and R = {R}, h_F != 0, dl != 0; the first exponent of x, l, t^(1/2) w outside the semigroup")
    cert["case_split"] = CASE.replace("w = c - d bounded (bounded spin)", "t^(1/2) w -> W != 0 (square-root spin)") + \
        " This certificate: the first-exponent step (clause P) in q = t^(1/2)."
    if split_poly is None:
        g, cof = lift_branch(dump_open(cert, steps), {})
        steps.append({"op": "exponent_identity", "target": g, "cofactors": cof,
                      "conclusion": "all exponents of x, l, Wt in q = t^(1/2) are integers (clause P)"})
    else:
        sp = {"op": "split", "kind": "zero_nonzero", "poly": split_poly, "inverse": "iW1", "zero": [], "nonzero": []}
        cert["steps"] = steps + [sp]
        # the dump holds the LAST open branch reached
        sp0 = dict(sp, zero=[{"op": "open"}], nonzero=[{"op": "unit", "cofactors": {}}])
        sp1 = dict(sp, zero=[{"op": "open"}], nonzero=[{"op": "open"}])
        d0 = dump_open_first(cert, steps + [sp0])
        d1 = dump_open_first(cert, steps + [sp1])
        g0, c0 = lift_branch(d0, {})
        g1, c1 = lift_branch(d1, {})
        print(f"  zero branch g = {g0} ({sum(map(len, c0.values()))} chars); nonzero branch g = {g1} "
              f"({sum(map(len, c1.values()))} chars)", flush=True)
        sp["zero"] = [{"op": "exponent_identity", "target": g0, "cofactors": c0, "semigroup": semigroup_zero,
                       "conclusion": f"all exponents in the semigroup generated by {semigroup_zero} (clause P)"}]
        sp["nonzero"] = [{"op": "exponent_identity", "target": g1, "cofactors": c1,
                          "conclusion": "all exponents of x, l, Wt in q = t^(1/2) are integers (clause P)"}]
        steps = steps + [sp]
    cert["steps"] = steps
    out = LANE / "cert" / f"alt1_R{R.replace('/', '_')}_sqrt_first_exponent{tag}.json"
    out.write_text(json.dumps(cert, indent=1))
    print(f"wrote {out} ({out.stat().st_size} bytes, {time.time()-t0:.1f} s)")


def dump_open_first(cert, steps):
    """like dump_open, but a branch closed by an empty unit fails: catch it after the open branch was dumped"""
    import importlib
    sys.path.insert(0, str(LANE))
    ck = importlib.import_module("check")
    c = dict(cert)
    c["steps"] = steps
    tmp = LANE / "work" / f"_draft_{os.getpid()}.json"
    tmp.write_text(json.dumps(c))
    dmp = LANE / "work" / f"_dump_{os.getpid()}.json"
    if dmp.exists():
        dmp.unlink()
    ck.DUMP = str(dmp)
    try:
        ck.Checker(tmp).run()
    except ck.CheckError:
        pass
    d = json.loads(dmp.read_text())
    tmp.unlink()
    dmp.unlink()
    return d


def sqrt_finite(R, N, hi, extra_nonzero=None, closing=None, tag="", den=1, zero=(), W0=None):
    """square-root spin, integral exponents in q = t^(1/2): coefficients of the residuals through q^hi"""
    ev = [] if closing is None else json.loads(Path(closing).read_text()).get("vars_extra", [])
    cert = header(R, N, False, ev)
    cert["ring"]["vars"] = [f"x{i}" for i in range(1, N + 1)] + [f"l{i}" for i in range(1, N + 1)] + \
        [f"W{i}" for i in range(0, N + 1)] + CONST + ["idl", "iW0"] + [v for v in ev if v not in ("iW0",)]
    cert["nonzero"] = {"dl": "idl", "W0": "iW0"}
    if extra_nonzero:
        cert["nonzero"].update(extra_nonzero)
        cert["ring"]["vars"] += [v for v in extra_nonzero.values() if v not in cert["ring"]["vars"]]
    cert["chart"] = chart_sqrt(R, N, False, den=den, zero=zero)
    cert["chart"]["series"]["Wt"]["coeffs"][0] = "W0" if W0 is None else W0
    if W0 is not None:
        cert["nonzero"].pop("W0")
        cert["ring"]["vars"] = [v for v in cert["ring"]["vars"] if v not in ("W0", "iW0")]
    if den > 1:
        cert["chart"]["ramification"] = (f"t = r^{2*den}, r = q^(1/{den}) chosen by Hensel: the first-exponent "
                                         f"certificate alt1_R{R.replace('/', '_')}_sqrt_first_exponent.json (branch "
                                         f"W^2 = 1) shows that all exponents of x, l, Wt in q lie in <1, 3/5>, i.e. "
                                         f"in r-units in <5, 3> = N minus {{1, 2, 4, 7}}; those coefficients are 0. "
                                         f"F' = F(r): the expansions embed F' in C((r)), so r is a uniformizer of the "
                                         f"induced place of F' (clause E, any index). W^2 = 1 gives W0 = {W0} (one "
                                         f"certificate per sign)")
    if den == 1:
      cert["chart"]["ramification"] = ("t = q^2: q = t^(1/2) chosen by Hensel; the first-exponent certificate "
                                     f"alt1_R{R.replace('/', '_')}_sqrt_first_exponent.json shows that x, l, Wt have "
                                     "only integral exponents in q, so q is a uniformizer (nu(q) = 1, nu(t) = 2)")
    cert["id"] = f"c398917b/alt1/R{R}/sqrt-spin/finite-N{N}" + tag
    cert["node"] = "c398917b, h_F != 0 part: X75 alternative 1 (= pole type (i) of [58f63063]), square-root spin"
    fe = f"alt1_R{R.replace('/', '_')}_sqrt_first_exponent.json"
    cert["stratum"] = (f"a type-(i) place of a D-invariant curve with square-root spin (t^(1/2) w -> W0 != 0), "
                       f"R = {R}, h_F != 0, dl != 0" + (", W0^2 != 1" if extra_nonzero else "") +
                       "; x, l, Wt = q w power series in q = t^(1/2) (integral exponents)")
    cert["case_split"] = (
        "[58f63063] (X73's pole table; input, not regenerated) gives at a type-(i) pole of a D-invariant curve: "
        "nu(t) > 0, x and l = 2(a-c-d)+dl t bounded with limits X and R X; here the square-root-spin branch "
        "t^(1/2) w -> W0 != 0. h_F != 0 gives X != 0, and the dilation of (R2) normalizes X = 1 (hand). The spin "
        f"value R = {R} of this branch is from the table (input). Integral exponents in q = t^(1/2): {fe} "
        + ("(its branch W^2 != 1, both sub-branches W^2 = 1/4 and W^2 != 1/4; the branch W^2 = 1 is the semigroup "
           "<1, 3/5> case, not covered here)" if extra_nonzero else "(PASS: rho - 3)")
        + f". This certificate: coefficients of the residuals through q^{hi} (each residual through its precision "
        "if lower), unit ideal.")
    cert["lemma_clause"] = "E, T, C"
    if den > 1:
        cert["stratum"] = (f"a type-(i) place of a D-invariant curve with square-root spin, R = {R}, h_F != 0, "
                           f"dl != 0, W^2 = 1 (X75's Z^2 = 4), W0 = {W0}; x, l, Wt in C[[r]], r = t^(1/10), "
                           f"exponents in <3, 5>")
        cert["case_split"] = cert["case_split"].split(" Integral exponents")[0] + (
            f" Branch W^2 = 1 of {fe} (PASS: exponents in <1, 3/5> in q units); W = +-1 by hand, here W0 = {W0}. "
            f"Coefficients of the residuals through r^{hi} (each through its precision if lower); unit ideal.")
    lo = {"R1_W12": -den, "R2_W21": -den, "W11": -den}
    his = {}
    import importlib
    sys.path.insert(0, str(LANE))
    ck = importlib.import_module("check")
    for _ in range(40):   # each residual through q^hi, or through its precision
        cert["residuals"] = residual_specs(lambda n: [lo.get(n, 0), his.get(n, hi)])
        cert["steps"] = [{"op": "open"}]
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
        out = LANE / "work" / f"sqrt_R{R.replace('/', '_')}_N{N}{tag}_eqs.json"
        out.write_text(json.dumps(d))
        print(f"wrote {out}: {len(d['eqs'])} equations, {sum(map(len, d['eqs'].values()))} chars")
        return cert
    cl = json.loads(Path(closing).read_text())
    cert["steps"] = cl["steps"]
    out = LANE / "cert" / f"alt1_R{R.replace('/', '_')}_sqrt_finite{tag}.json"
    out.write_text(json.dumps(cert, indent=1))
    print(f"wrote {out} ({out.stat().st_size} bytes)")
    return cert


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "sqrt_finite":
        cl = [a[8:] for a in sys.argv[5:] if a.startswith("closing=")]
        if "r5" in sys.argv[5:]:     # W^2 = 1 branch: r = q^(1/5), exponents in <3, 5>, W0 = +-1
            w0 = [a[3:] for a in sys.argv[5:] if a.startswith("W0=")][0]
            sqrt_finite(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), closing=cl[0] if cl else None,
                        tag=f"_W0{'p' if w0 == '1' else 'm'}1", den=5, zero=(1, 2, 4, 7), W0=w0)
            sys.exit(0)
        sqrt_finite(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]),
                    {"W0^2 - 1": "iW01"} if "nz" in sys.argv[5:] else None,
                    closing=cl[0] if cl else None, tag="_W2ne1" if "nz" in sys.argv[5:] else "")
    if mode == "sqrt_fe":
        fe_sqrt_cert(sys.argv[2], *(sys.argv[3:4] or [None]),
                     semigroup_zero=sys.argv[4].split(",") if len(sys.argv) > 4 else None)
    if mode == "sqrt_elim":
        fe_sqrt_explore_elim(sys.argv[2])
    if mode == "fe":
        fe_cert(int(sys.argv[2]))
    elif mode == "finite":
        finite_cert(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else None)
