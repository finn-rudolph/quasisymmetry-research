"""Leading forms of the field and of the eight rows in the grading
       deg t = deg c = deg d = deg a = deg u = deg v = 1,  deg eta = 2   (constants: degree 0).
Checks (exact, over Q, all constants symbolic):
  * the leading form of each D(x) and of each row contains no constant except dl;
  * in the leading form of row l every monomial is dl^j t^i c^p d^q (a,u,v,e)^.. with i-j = nu_l, i >= nu_l,
    p >= 1, q >= 1, where nu = (2,1,0,3,2,1,0,-1); hence
        lead(R_l) = dl^(-nu_l) * T^(nu_l) c d * P_l(T,c,d,a,u,v,e),   T = dl*t,
    with P_l a polynomial with rational coefficients, weighted homogeneous of degree (4,5,5,6,6,6,6,6);
  * the leading form of D(x) is F_x(T,c,d,a,u,v,e) (times 1/dl for x = t), a quadratic (cubic for eta) form.
Writes Ptop.txt, Ftop.txt (Singular syntax, variables T,c,d,a,u,v,e).
Run from proof/:   python3 alllarge_top.py
"""
import sys
sys.path.insert(0, "../rows")
import laurent
from laurent import ALL, CHART, CONST
L = laurent.load("../rows")
ix = {n: i for i, n in enumerate(ALL)}
W = dict(t=1, c=1, d=1, a=1, u=1, v=1, e=2)
NU = (2, 1, 0, 3, 2, 1, 0, -1)
DEG = (4, 5, 5, 6, 6, 6, 6, 6)

def deg(ex):
    return sum(ex[ix[k]] * w for k, w in W.items())

def lead(f):
    m = max(deg(ex) for ex in f)
    return m, {ex: co for ex, co in f.items() if deg(ex) == m}

def only_dl(f):
    return all(ex[ix[k]] == 0 for ex in f for k in CONST if k != "dl")

def to_T(f, nu, pc, pd, pT=None):
    """f = dl^(-nu) * T^pT c^pc d^pd * q(T,c,d,a,u,v,e) with T = dl*t; return q as a dict (pT defaults to nu)."""
    if pT is None:
        pT = nu
    out = {}
    for ex, co in f.items():
        i, j = ex[ix["t"]], ex[ix["dl"]]
        assert i - j == nu, (i, j, nu)
        key = (i - pT, ex[ix["c"]] - pc, ex[ix["d"]] - pd, ex[ix["a"]], ex[ix["u"]], ex[ix["v"]], ex[ix["e"]])
        assert min(key) >= 0, key
        assert key not in out
        out[key] = co
    return out

def sing(f):
    names = ("T", "c", "d", "a", "u", "v", "e")
    terms = []
    for ex, co in sorted(f.items()):
        mon = "*".join(f"{n}^{k}" for n, k in zip(names, ex) if k)
        terms.append(f"({co})" + ("*" + mon if mon else ""))
    return "+".join(terms)

P = []
for l, name in enumerate(laurent.ROWS):
    m, tp = lead(L.chart[name])
    assert only_dl(tp), name
    q = to_T(tp, NU[l], 1, 1)
    d = {sum(k[:6]) + 2 * k[6] for k in q}
    assert d == {DEG[l]}, (name, d)
    assert m == DEG[l] + NU[l] + 2
    P.append(q)
    print(f"{name}: leading degree {m}, {len(tp)} terms, only dl; P_{l} homogeneous of degree {DEG[l]}")
# P_0 contains eta^2 only in the term -16*eta^2 (used in the remark after Lemma 4.2)
assert {k: v for k, v in P[0].items() if k[6] == 2} == {(0, 0, 0, 0, 0, 0, 2): -16}
F = []
for x in CHART:
    m, tp = lead(L.field[x])
    assert only_dl(tp), x
    assert m == (3 if x == "e" else 2)
    # leading form of D(t) is dl^(-1) * F_T(T,c,d,a), where F_T is the leading form of D(T), T = dl*t
    q = to_T(tp, 1 if x == "t" else 0, 0, 0, pT=0)
    F.append(q)
    print(f"D_{x}: leading degree {m}, {len(tp)} terms, only dl")
open("Ptop.txt", "w").write("ideal P = " + ",\n".join(sing(q) for q in P) + ";\n")
open("Ftop.txt", "w").write("ideal F = " + ",\n".join(sing(q) for q in F) + ";\n")
print("all checks passed; wrote Ptop.txt, Ftop.txt")
