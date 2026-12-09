"""M176 referee: own engine for Lemma A (Kovalevskaya matrix of the chart field at the type-(ii) balance).

Independent code (no laurent.py, no lane code): own regex parser of swarm/M146/attach/rows/field.txt, sympy for the
algebra.  Checks, with all fourteen constants symbolic:
  1. every monomial of D(y_i) has chart weight <= m_i + 1 ((R2) weights of the chart variables; t^-1, c^-1, d^-1
     count -wt), i.e. f_i(s, U) = m_i U_i + s^(m_i+1) D_i(s^-m U) has no negative power of s;
  2. the top part (chart weight exactly m_i + 1) at the balance U0 = (-1/4, 1/2, 1/2, 0, -1, -1, eta0): f(0, U0) = 0
     forces eta0 = 0 and then vanishes;
  3. the Jacobian of f(0, .) at U0 and its characteristic polynomial.
The derivation is read as a vector field on (t, c, d, a, u, v, e): D t = D_t, ..., D e = D_e (the file's components);
D u is checked against A + e - u^2 (NPN Sec. 4).
Run: SW_MEM_GB=1 swarm/sw run M176 swarm/M176/review/own_kovalevskaya.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
TXT = (ROOT / "swarm/M146/attach/rows/field.txt").read_text()

CH = ["t", "c", "d", "a", "u", "v", "e"]
INV = {"ti": "t", "ci": "c", "di": "d"}
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
SYM = {n: sp.Symbol(n) for n in CH + CONST}
W = {"t": -2, "c": 1, "d": 1, "a": 1, "u": 1, "v": 1, "e": 2}

polys = {}
for name, body in re.findall(r"poly\s+(\w+)\s*=\s*([^;]+);", TXT):
    polys[name] = body.replace("\n", "")
print("components in field.txt:", sorted(polys))


def parse(body):
    """Return list of (coef: Rational, {var: exp}) for a Singular polynomial string."""
    terms = []
    for sgn, mono in re.findall(r"([+-]?)([^+-]+)", body):
        coef = sp.Rational(-1 if sgn == "-" else 1)
        ex = {}
        for fac in mono.split("*"):
            fac = fac.strip()
            if re.fullmatch(r"\d+(/\d+)?", fac):
                coef *= sp.Rational(fac)
                continue
            m = re.fullmatch(r"([A-Za-z]\w*)(\^(\d+))?", fac)
            assert m, fac
            v, e = m.group(1), int(m.group(3) or 1)
            ex[v] = ex.get(v, 0) + e
        terms.append((coef, ex))
    return terms


def chart_weight(ex):
    w = 0
    for v, e in ex.items():
        if v in W:
            w += W[v] * e
        elif v in INV:
            w -= W[INV[v]] * e
        else:
            assert v in CONST, v
    return w


def to_expr(terms, subs):
    out = 0
    for coef, ex in terms:
        term = coef
        for v, e in ex.items():
            term *= subs[v] ** e
        out += term
    return out


comp = {n: parse(polys["D_" + n]) for n in CH}
A = parse(polys["A"])
# (0) D u = A + e - u^2, D v = A - e - v^2 as polynomials
base = {**SYM, **{k: 1 / SYM[v] for k, v in INV.items()}}
assert sp.expand(to_expr(comp["u"], base) - (to_expr(A, base) + SYM["e"] - SYM["u"] ** 2)) == 0
assert sp.expand(to_expr(comp["v"], base) - (to_expr(A, base) - SYM["e"] - SYM["v"] ** 2)) == 0
print("D_u = A + e - u^2 and D_v = A - e - v^2: OK")

# (1) chart weights
for n in CH:
    ws = sorted({chart_weight(ex) for _, ex in comp[n]})
    print(f"D_{n}: {len(comp[n])} terms, chart weights {ws}, target m+1 = {W[n] + 1}")
    assert max(ws) <= W[n] + 1, n
print("no monomial above chart weight m_i + 1: f is polynomial in s")

# (2), (3) top parts in U-variables: substitute y = U (top part is homogeneous, s drops out)
U = {n: sp.Symbol("U" + n) for n in CH}
subsU = {**{n: U[n] for n in CH}, **{k: 1 / U[v] for k, v in INV.items()}, **{c: SYM[c] for c in CONST}}
f0 = {}
for n in CH:
    top = [(c, ex) for c, ex in comp[n] if chart_weight(ex) == W[n] + 1]
    f0[n] = sp.expand(W[n] * U[n] + to_expr(top, subsU))
    consts = sorted(str(s) for s in f0[n].free_symbols if str(s) in CONST)
    print(f"top part of D_{n}: {len(top)} terms; constants in it: {consts}")
bal = {U["t"]: sp.Rational(-1, 4), U["c"]: sp.Rational(1, 2), U["d"]: sp.Rational(1, 2), U["a"]: 0,
       U["u"]: -1, U["v"]: -1}
eq = sp.simplify(f0["u"].subs(bal))
sol = sp.solve(eq, U["e"])
print("f_u(0, U0) =", eq, "-> U_e(0) =", sol)
assert sol == [0]
bal[U["e"]] = 0
vals = {n: sp.simplify(f0[n].subs(bal)) for n in CH}
print("f(0, U0) =", vals)
assert all(v == 0 for v in vals.values())
J = sp.Matrix([[sp.simplify(sp.diff(f0[i], U[j]).subs(bal)) for j in CH] for i in CH])
print("Jacobian (rows/cols t c d a u v e):")
for i, n in enumerate(CH):
    print("  ", n, [str(x) for x in J.row(i)])
lam = sp.Symbol("lam")
cp = sp.factor(J.charpoly(lam).as_expr())
print("characteristic polynomial:", cp)
print("free symbols:", sorted(map(str, cp.free_symbols)))
expect = sp.expand((lam + 1) * (lam - 1) ** 3 * (lam - 2) * (lam - 3) * (lam - 4))
ok = sp.expand(cp - expect) == 0
# eigenspace at 1 (resonances): rank of J - I
print("rank(J - I) =", (J - sp.eye(7)).rank(), " (7 - rank = geometric multiplicity of eigenvalue 1)")
print("Lemma A spectrum:", "CONFIRMED" if ok else "DIFFERENT")
sys.exit(0 if ok else 1)
