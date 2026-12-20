"""Referee of M288: the statements of swarm/M288/lean/FlatRows.lean (compiled by the referee) compared
with the rows derived independently in rederive.py. Parses the Lean text; no use of rows_check.py.
Run: swarm/sw run M288 swarm/M288/review/lean_vs_derived.py
"""
import re
import runpy
import sys

import sympy as sp

sys.argv = ["rederive.py"]
G = runpy.run_path("swarm/M288/review/rederive.py")
from dalg import sub, is_zero, at, mul, add, Fr  # noqa: E402  (path set by rederive)

src = open("swarm/M288/lean/FlatRows.lean").read()
GREEK = {"α": "al", "β": "be", "δ": "de", "κ": "kap", "φ₁": "ph1", "φ₂": "ph2", "φ₃": "ph3", "φ₄": "ph4", "φh": "phh"}


def statement(name):
    m = re.search(r"theorem %s\s*:(.*?):= by" % re.escape(name), src, re.S)
    return " ".join(m.group(1).split())


def to_poly(text):
    for k, v in GREEK.items():
        text = text.replace(k, v)
    text = re.sub(r"\b[gz]\.(\w+)", r"\1", text)
    while "p." in text:
        new = re.sub(r"p\.([TXP]) ([A-Za-z_]\w*)(?![\w.])", r"\1_\2", text)
        new = re.sub(r"\(([A-Za-z_]\w*)\)", r"\1", new)
        assert new != text, text[:200]
        text = new
    text = text.replace("^", "**")
    names = set(re.findall(r"[A-Za-z_]\w*", text))
    loc = {n: sp.Symbol(n) for n in names}
    ex = sp.expand(sp.parse_expr(text, local_dict=loc, evaluate=True))
    out = {}
    for term in sp.Add.make_args(ex):
        cf, rest = term.as_coeff_Mul()
        mono = {}
        for fac in (sp.Mul.make_args(rest) if rest != 1 else ()):
            base, e = fac.as_base_exp()
            name = base.name
            parts = name.split("_")
            atom = parts[-1]
            for op in reversed(parts[:-1]):
                atom = "%s[%s]" % (op, atom)
            if atom == "ci":
                atom, e = "c", -int(e)
            mono[atom] = mono.get(atom, 0) + int(e)
        mm = tuple(sorted((a, e) for a, e in mono.items() if e != 0))
        out[mm] = out.get(mm, 0) + Fr(int(cf.p), int(cf.q))
    return {m: c for m, c in out.items() if c != 0}


def side(name):
    st = statement(name)
    lhs, rhs = st.split(" = ", 1)
    return sub(to_poly(lhs), to_poly(rhs))


R = G["R"]
checks = {
    "cPe": sub(mul(at("c"), at("P[e]")), R["cPe"]),
    "Pe": sub(at("P[e]"), R["Pe"]),
    "Xe": sub(at("X[e]"), R["Xe"]),
    "Ps": sub(at("P[s]"), R["Ps"]),
    "constraint": G["R0"],
    "Pr": sub(at("P[r]"), G["Pr"]),
    "Pw": sub(at("P[w]"), G["Pw"]),
}
for name, mine in checks.items():
    lean = side(name)
    if name == "constraint":
        # stated as  expr = 0  or  0 = expr
        diff1, diff2 = sub(lean, mine), add(lean, mine)
        is_zero(diff1 if len(diff1) <= len(diff2) else diff2, "Lean statement %s vs derived" % name)
    else:
        is_zero(sub(lean, mine), "Lean statement %s vs derived" % name)
    print("FlatRows.%-10s statement = the independently derived row (%d terms)" % (name, len(lean)))
print("ALL LEAN STATEMENTS AGREE")
