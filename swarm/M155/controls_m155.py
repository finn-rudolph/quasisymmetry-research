#!/usr/bin/env python3
"""M155: negative controls for the rules check.py adds to M152's checker (FORMAT_M155.md).

Each control is a wrong certificate built from a correct one; it must FAIL, with a FAIL line containing the expected
fragment (so that it fails at the intended rule).  Then, for each new certificate given with --certs: it must PASS, a
perturbed row (NAME:TERM) must FAIL, and its first stored cofactor + 1 must FAIL.

Usage (repository root):  swarm/sw run M155 swarm/M155/controls_m155.py [--certs CERT.json:NAME:TERM ...]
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
M152 = HERE.parent / "M152" / "cert"
MINE = HERE / "cert"


def run(path, mutate=None):
    args = [sys.executable, str(CHECK)] + (["--mutate-row", mutate] if mutate else []) + [str(path)]
    r = subprocess.run(args, capture_output=True, text=True)
    for ln in r.stdout.splitlines():
        if ln.startswith("FAIL") or ln.startswith("INCOMPLETE"):
            return "FAIL", ln
    for ln in r.stdout.splitlines():
        if ln.startswith("PASS"):
            return "PASS", ln
    return "FAIL", (r.stdout + r.stderr)[-300:]


def load(p):
    c = json.loads(Path(p).read_text())
    c["input"]["dir"] = str((Path(p).parent / c["input"]["dir"]).resolve())
    return c


def defs_replace(c, name, text, before=None):
    d = c["chart"]["define"]
    if before is None:
        for item in d:
            if item[0] == name:
                item[1] = text
                return c
        raise KeyError(name)
    i = [k for k, _ in d].index(before)
    d.insert(i, [name, text])
    return c


def first_cofactor(steps):
    for st in steps:
        if st["op"] in ("unit", "identity", "exponent_identity") and isinstance(st.get("cofactors"), dict):
            return st
        if st["op"] == "split":
            for key in ("zero", "nonzero", "one"):
                if key in st:
                    r = first_cofactor(st[key])
                    if r:
                        return r
            for br in st.get("branches", []):
                r = first_cofactor(br)
                if r:
                    return r
    return None


def controls():
    alt2 = load(M152 / "curve_ii_alt2.json")
    fe2 = load(MINE / "alt1_R2_first_exponent.json")
    out = []

    # ---- item 1: genericity
    c = copy.deepcopy(alt2)
    defs_replace(c, "c", "(V/p + x + x)/2")
    defs_replace(c, "d", "(V/p + x - x)/2")
    out.append(("G1 alt2: w replaced by x (referee's last probe)", c, "does not enter"))
    c = copy.deepcopy(alt2)
    del c["chart"]["series"]["w"]
    c["ring"]["vars"] = [v for v in c["ring"]["vars"] if not (v.startswith("w") and v[1:].isdigit())]
    defs_replace(c, "c", "(V/p + x + x)/2")
    defs_replace(c, "d", "(V/p + x - x)/2")
    out.append(("G2 alt2: series w removed (2 series, 3 free coordinates)", c, "free coordinates"))
    c = copy.deepcopy(fe2)
    defs_replace(c, "d", "(x - l/2 + w)/2")
    out.append(("G3 alt1 R2: d = c (singular Jacobian)", c, "Jacobian determinant"))

    # ---- item 3: aliases and derivatives of series in coordinates
    c = copy.deepcopy(alt2)
    defs_replace(c, "cc", "c", before="u")
    defs_replace(c, "u", "D(cc)/cc - sigma")
    out.append(("A1 alt2: alias cc = c, u = D(cc)/cc - sigma", c, "D(...) of something other than a coordinate"))
    c = copy.deepcopy(alt2)
    defs_replace(c, "a", "x - dl*t/2 + 0*D(x)")
    out.append(("A2 alt2: a depends on D(x) (a series)", c, "D(...) of something other than a coordinate"))
    c = copy.deepcopy(alt2)
    defs_replace(c, "Dc", "D(c)", before="u")
    defs_replace(c, "u", "Dc/c - sigma")
    out.append(("A3 alt2: u through a helper Dc = D(c) is fine for c, but the helper is in u's closure",
                c, None))   # allowed (D of a coordinate): must PASS; listed to show the rule is not too strict

    # ---- twisted charts (clause T)
    c = copy.deepcopy(fe2)
    for r in c["residuals"]:
        if r["name"] == "R1_W12":
            r["clear"] = [0, 0, 0]
    out.append(("T1 twisted: t*R1_W12 not cleared (clear [0,0,0])", c, "does not clear the denominators"))
    c = copy.deepcopy(fe2)
    c["chart"]["define"].append(["u", "c"])
    out.append(("T2 twisted: the chart defines u", c, "built by the checker"))
    c = copy.deepcopy(fe2)
    c["chart"]["field_check"] = ["D(c) - D_c", "D(d) - D_d"]
    out.append(("T3 twisted: D(t) - D_t not a field check", c, "must be field checks"))
    c = copy.deepcopy(load(MINE / "alt1_R2_first_exponent.json"))
    c["residuals"].append({"name": "Dt", "basic": "D(t) - D_t", "clear": [0, 0, 0], "scale": "1", "orders": [0, 0]})
    out.append(("T4 twisted: D(t) - D_t demoted to a residual", c, "must be a field check, not a residual"))
    c = copy.deepcopy(fe2)
    c["format"] = "M152/1"
    out.append(("T5 twisted chart under format M152/1", c, "format M152/1"))
    c = copy.deepcopy(fe2)
    c["residuals"][0]["scale"] = "0"
    out.append(("T6 twisted: scale 0", c, "scale 0"))

    # ---- first-exponent charts (clause P)
    c = copy.deepcopy(fe2)
    st = first_cofactor(c["steps"])
    st["target"] = f"({st['target']})*(2*rho - 1)"
    st["cofactors"] = {k: f"({v})*(2*rho - 1)" for k, v in st["cofactors"].items()}
    out.append(("P1 exponent: g*(2 rho - 1) (identity holds, root 1/2)", c, "outside the semigroup"))
    c = copy.deepcopy(fe2)
    first_cofactor(c["steps"])["semigroup"] = ["2"]
    out.append(("P2 exponent: semigroup without 1", c, "semigroup must contain 1"))
    c = copy.deepcopy(fe2)
    for s in c["steps"]:
        if s["op"] == "minors":
            s["amplitudes"] = ["AA", "UU"]
    out.append(("P3 minors: not all amplitudes", c, "amplitudes must be all"))
    c = copy.deepcopy(fe2)
    c["residuals"][0]["orders"] = [1, 1]
    out.append(("P4 residual not at its formal order", c, "formal order"))
    c = copy.deepcopy(fe2)
    c["chart"]["series"]["l"]["leading"] = "X0"
    out.append(("P5 leading value is a jet", c, "jet"))
    c = copy.deepcopy(fe2)
    c["chart"]["D_uniformizer"] = "-l*p + p^2"
    out.append(("P6 D(p) not p*Phi(S)", c, "p times a polynomial"))
    c = copy.deepcopy(fe2)
    st = first_cofactor(c["steps"])
    st["target"] = f"({st['target']})*w0"
    st["cofactors"] = {k: f"({v})*w0" for k, v in st["cofactors"].items()}
    out.append(("P7 exponent: target not univariate in rho", c, "not univariate"))
    c = copy.deepcopy(fe2)
    c["chart"]["series"]["l"]["jets"] = c["chart"]["series"]["l"]["jets"][:2]
    out.append(("P8 too few jets (a jet beyond the last is needed)", c, "jet order exceeded"))
    c = copy.deepcopy(fe2)
    c["chart"]["series"]["w"]["jets"][1] = "X1"
    out.append(("P9 a jet symbol used twice", c, "not fresh"))
    c = copy.deepcopy(fe2)
    c["chart"]["amplitudes"]["w"] = "AA"
    out.append(("P10 amplitudes not distinct", c, "not distinct"))
    c = copy.deepcopy(load(MINE / "alt1_R2_sqrt_first_exponent.json"))
    for st in c["steps"]:
        if st["op"] == "split":
            st["zero"][0]["semigroup"] = ["1"]
    out.append(("P11 sqrt R=2, W^2 = 1 branch claimed integral (its g has the root 3/5)", c, "outside the semigroup"))
    c = copy.deepcopy(load(MINE / "alt1_R2_sqrt_first_exponent.json"))
    for st in c["steps"]:
        if st["op"] == "split":
            st["zero"][0]["semigroup"] = ["1", "3/10"]
            st["zero"][0]["target"] = f"({st['zero'][0]['target']})*(10*rho - 1)"
            st["zero"][0]["cofactors"] = {k: f"({v})*(10*rho - 1)" for k, v in st["zero"][0]["cofactors"].items()}
    out.append(("P12 semigroup <1, 3/10> does not contain the root 1/10", c, "outside the semigroup"))
    # row 2 (alt. 3): D(p) = p^(1+k) Phi with k = chart D_shift; without the key the shift is 0 and D(p) = -M/2 fails
    if (MINE / "alt3_first_exponent.json").exists():
        c = load(MINE / "alt3_first_exponent.json")
        del c["chart"]["D_shift"]
        out.append(("P13 alt3: D_shift removed (D(p) = -M/2 is not p*Phi)", c, "D(p) must be p times a polynomial"))
    return out


def main(argv):
    ok = True
    tmp = Path(tempfile.mkdtemp(prefix="m155ctl_"))
    for name, c, frag in controls():
        p = tmp / ("ctl_" + name.split()[0] + ".json")
        p.write_text(json.dumps(c))
        st, line = run(p)
        if frag is None:
            good = st == "PASS"
        else:
            good = st == "FAIL" and frag in line
        ok &= good
        print(f"{name}: {st} {line[:220]!r} [{'ok' if good else 'WRONG'}]", flush=True)
    if "--certs" in argv:
        for spec in argv[argv.index("--certs") + 1:]:
            path, _, term = spec.partition(":")
            st, line = run(path)
            good = st == "PASS"
            print(f"{Path(path).name}: as is: {st} [{'ok' if good else 'WRONG: must pass'}]", flush=True)
            ok &= good
            st, line = run(path, mutate=term)
            good = st == "FAIL"
            print(f"{Path(path).name}: row perturbed by {term}: {st} {line[:160]!r} "
                  f"[{'ok' if good else 'WRONG: must fail'}]", flush=True)
            ok &= good
            c = load(path)
            stp = first_cofactor(c["steps"])
            if stp is not None:
                k = sorted(stp["cofactors"])[0]
                stp["cofactors"][k] = f"({stp['cofactors'][k]}) + 1"
                p = tmp / ("cof_" + Path(path).name)
                p.write_text(json.dumps(c))
                st, line = run(p)
                good = st == "FAIL"
                print(f"{Path(path).name}: cofactor {k} + 1: {st} {line[:160]!r} "
                      f"[{'ok' if good else 'WRONG: must fail'}]", flush=True)
                ok &= good
    print("CONTROLS OK" if ok else "CONTROLS FAILED", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
