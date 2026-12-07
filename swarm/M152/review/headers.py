"""M152 referee: the header of every certificate (what is proved), for the audit of REVIEW.md verdict 2.
Checks mechanically: constants = the 14 names of the statements; every residual expression is a canonical row,
a field residual D(y) - D_y, or a product of one with a monomial; the static substitution is invertible (linear,
determinant != 0); and lists the field checks. Usage: python headers.py CERT_DIR"""
import json, re, sys, glob, os
import sympy as sp

C14 = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
ROWS = ["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]
ok_all = True
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.json"))):
    c = json.load(open(f))
    print(f"== {os.path.basename(f)}  id={c['id']}")
    cons = c["ring"]["constants"]
    good_c = sorted(cons) == sorted(C14)
    print(f"   constants: {'the 14 of the statements' if good_c else 'DIFFERENT: ' + str(cons)}")
    print(f"   nonzero: {c.get('nonzero', {})}")
    ch = c["chart"]
    print(f"   chart kind: {ch['kind']}")
    for k, v in ch.items():
        if k in ("kind",):
            continue
        s = json.dumps(v)
        print(f"   chart.{k}: {s[:600]}{' ...' if len(s) > 600 else ''}")
    if ch["kind"] == "static":
        sub = ch["substitution"]
        tgt = [k for k, v in sub.items() if v != k]
        # A is the canonical field polynomial A of field.txt (a function of the chart, not a new symbol); the chart
        # symbols t, c, d, a, u, v, e and their inverses are not new either
        old_syms = {"A", "t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e"}
        new = sorted({str(x) for k in tgt for x in sp.sympify(sub[k]).free_symbols} - old_syms)
        M = sp.Matrix([[sp.diff(sp.sympify(sub[k]), sp.Symbol(n)) for n in new] for k in tgt])
        lin = all(sp.Poly(sp.sympify(sub[k]), *[sp.Symbol(n) for n in new]).total_degree() <= 1 for k in tgt)
        inv = lin and M.shape[0] == M.shape[1] and M.det() != 0
        print(f"   substitution {tgt} <- {new}: linear and invertible: {inv}")
        ok_all &= inv
    for r in c["residuals"]:
        e = r["expr"]
        toks = re.findall(r"[A-Za-z_][A-Za-z_0-9]*(?:\([a-z]+\))?", e)
        rows = [t for t in toks if t in ROWS]
        fld = re.findall(r"D\((\w+)\)\s*-\s*D_(\w+)", e)
        kind = ("row " + ",".join(rows)) if rows else ("field residual " + str(fld) if fld else "OTHER")
        print(f"   residual {r['name']}: {e[:160]}  [{kind}]  " +
              ", ".join(f"{k}={json.dumps(v)[:80]}" for k, v in r.items() if k not in ('name', 'expr')))
        ok_all &= kind != "OTHER"
    ok_all &= good_c
print("all headers: constants = 14, residuals rows or field residuals, substitutions invertible:", ok_all)
