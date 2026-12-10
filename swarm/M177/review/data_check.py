"""M177 referee: the witness data against their sources, with my own parse and Mathlib's Sylvester convention.

- C8: kappa * R from lean/QS/Data/CertElimC8.lean equals det(Mathlib's sylvester P Q 4 3) built from X89's printed
  P, Q (swarm/X89/collision_certificate.txt, position (1,3,5)); R's primitive part equals X89's printed resultant up
  to sign; P1 = g^2 S1 and P2 = g^2 S2 with P_i = (X89's primitive resultant) * P(0, g) up to sign, positions
  (1,3,5) and (1,2,3); gcd over Q of the two = g^2.
- X73: the constant equals det(sylvester f h 3 4) for X73's f, h.
- C3: det mod 65521 of the 161 x 161 minor (accepted data) and of the singular control, by my own elimination.
- C6: det of the stored matrix.
Run: SW_CORES=8-11 swarm/sw run M177 swarm/M177/review/data_check.py
"""
import re
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / "lean/QS/Data"
g = sp.Symbol("g")
ZRE = r"Int\.(?:ofNat|negSucc) \(nat_lit \d+\)"


def zval(s):
    m = re.fullmatch(r"Int\.ofNat \(nat_lit (\d+)\)", s.strip())
    if m:
        return int(m.group(1))
    m = re.fullmatch(r"Int\.negSucc \(nat_lit (\d+)\)", s.strip())
    return -int(m.group(1)) - 1


def block(text, name):
    i = text.index(f"def {name} ")
    j = text.find("\n/--", i)
    return text[i: j if j > 0 else len(text)]


def field(blk, fname):
    m = re.search(rf"^  {fname} := (.*?)(?=^  \w+ :=|\Z)", blk, re.S | re.M)
    return m.group(1)


def sylv_det(fc, gc):
    m, n = len(fc) - 1, len(gc) - 1
    N = m + n
    A = sp.zeros(N, N)
    for i in range(N):
        for j in range(N):
            if j < m:
                A[i, j] = gc[i - j] if j <= i <= j + n else 0
            else:
                j1 = j - m
                A[i, j] = fc[i - j1] if j1 <= i <= j1 + m else 0
    return sp.expand(A.det(method="berkowitz"))


def cpolys(s):   # a list of certificate polynomials in x0 = g: [[(c, code), ...], ...]
    out = []
    for inner in re.findall(r"\[((?:\(" + ZRE + r", nat_lit \d+\)(?:, )?)*)\]", s):
        terms = re.findall(r"\((" + ZRE + r"), nat_lit (\d+)\)", inner)
        out.append(sum(zval(c) * g ** int(k) for c, k in terms))
    return out


def elim(s):
    return sum(zval(c) * g ** int(e) for c, e in re.findall(r"\((" + ZRE + r"), \[nat_lit (\d+)\]\)", s))


def zlist(s):
    return [zval(x) for x in re.findall(ZRE, s)]


def x89():
    t = (ROOT / "swarm/X89/collision_certificate.txt").read_text().splitlines()
    out = {}
    for k, line in enumerate(t):
        m = re.match(r"k=0, position \((\d, \d, \d)\)", line)
        if not m:
            continue
        pos = m.group(1)
        p0, res = t[k + 1].split(" ; resultant = ")
        P0 = sp.sympify(p0.split("=", 1)[1].replace("^", "**"))
        RES = sp.sympify(res.replace("^", "**"))
        P = [sp.sympify(t[k + 3 + i]) for i in range(5)]
        Q = [sp.sympify(t[k + 9 + i]) for i in range(4)]
        out[pos] = (P0, RES, P, Q)
    return out


def main():
    X = x89()
    c8 = (D / "CertElimC8.lean").read_text()
    b = block(c8, "res135")
    f, gg = cpolys(field(b, "f")), cpolys(field(b, "g"))
    kappa, R = zval(field(b, "content")), elim(field(b, "elim"))
    P0, RES, P, Q = X["1, 3, 5"]
    print("C8 f == X89 P (Y^0..Y^4):", all(sp.expand(a - c) == 0 for a, c in zip(f, P)) and len(f) == 5)
    print("C8 g == X89 Q (Y^0..Y^3):", all(sp.expand(a - c) == 0 for a, c in zip(gg, Q)) and len(gg) == 4)
    T = sylv_det(P, Q)
    print("C8 det(Mathlib sylvester P Q 4 3) == kappa * R:", sp.expand(T - kappa * R) == 0)
    print("C8 R == +- X89 printed primitive resultant (as printed, with its square factor):",
          sp.expand(R - RES) == 0, sp.expand(R + RES) == 0, "deg R =", sp.degree(R, g))
    # gcd witness
    b = block(c8, "gcd")
    S1, S2 = zlist(field(b, "S1")), zlist(field(b, "S2"))
    G1, G2 = zlist(field(b, "G1")), zlist(field(b, "G2"))
    P1, P2 = elim(field(b, "P1")), elim(field(b, "P2"))
    s1 = sum(c * g ** i for i, c in enumerate(S1))
    s2 = sum(c * g ** i for i, c in enumerate(S2))
    g1 = sum(c * g ** i for i, c in enumerate(G1))
    g2 = sum(c * g ** i for i, c in enumerate(G2))
    print("gcd: G1 = G2 = g^2:", sp.expand(g1 - g ** 2) == 0 and sp.expand(g2 - g ** 2) == 0)
    print("gcd: P1 = G1 S1, P2 = G2 S2:", sp.expand(P1 - g1 * s1) == 0, sp.expand(P2 - g2 * s2) == 0)
    for name, Pi in (("1, 3, 5", P1), ("1, 2, 3", P2)):
        P0, RES, _, _ = X[name]
        print(f"gcd: P at ({name}) == +- X89's resultant * P(0, g):",
              sp.expand(Pi - RES * P0) == 0 or sp.expand(Pi + RES * P0) == 0)
    print("gcd over Q of P1, P2:", sp.factor(sp.gcd(P1, P2)), "; of S1, S2:", sp.gcd(s1, s2))
    # X73
    x73 = (D / "CertElimX73.lean").read_text()
    b = block(x73, "resConst")
    fx = [sp.Integer(zval(c)) for c in re.findall(r"\((" + ZRE + r"), nat_lit 0\)", field(b, "f"))]
    hx = [sp.Integer(zval(c)) for c in re.findall(r"\((" + ZRE + r"), nat_lit 0\)", field(b, "g"))]
    v = sp.Symbol("v")
    print("X73 f == 2(3v^3+26v^2+8v+152):", sp.expand(sum(c * v ** i for i, c in enumerate(fx))
                                                      - 2 * (3 * v ** 3 + 26 * v ** 2 + 8 * v + 152)) == 0)
    print("X73 h == v^4-57v^3-1362v^2-52v+552:", sp.expand(sum(c * v ** i for i, c in enumerate(hx))
                                                           - (v ** 4 - 57 * v ** 3 - 1362 * v ** 2 - 52 * v + 552)) == 0)
    Tx = sylv_det(fx, hx)
    kx = zval(field(b, "content"))
    Rx = zval(re.findall(ZRE, field(b, "elim"))[0])
    print("X73 det(Mathlib sylvester f h 3 4) =", Tx, "; stored kappa*R =", kx * Rx, "; equal:", Tx == kx * Rx,
          "; (-24)^3 * 398856092112 =", (-24) ** 3 * 398856092112)
    gk2 = [sp.Rational(-c, 24) for c in hx]
    print("X73 det(sylvester f (g k^2) 3 4) =", sylv_det(fx, gk2), "(X73 prints 398856092112)")
    # C3
    c3 = (D / "CertMinorC3.lean").read_text()
    rows_txt = field(block(c3, "rows161"), "XX") if False else c3[c3.index("def rows161"): c3.index("def cp80")]
    rows = [[(int(j), zval(v)) for j, v in re.findall(r"\(nat_lit (\d+), (" + ZRE + r")\)", r)]
            for r in re.findall(r"\[((?:\(nat_lit \d+, " + ZRE + r"\)(?:, )?)+)\]", rows_txt)]
    r0s = c3[c3.index("def row0_singular"): c3.index("def minor161_singular")]
    row0s = [(int(j), zval(v)) for j, v in re.findall(r"\(nat_lit (\d+), (" + ZRE + r")\)", r0s)]
    p = 65521

    def detmod(rs):
        A = [[0] * 161 for _ in range(161)]
        for i, r in enumerate(rs):
            for j, v in r:
                A[i][j] = (A[i][j] + v) % p
        det = 1
        for c in range(161):
            piv = next((i for i in range(c, 161) if A[i][c]), None)
            if piv is None:
                return 0
            if piv != c:
                A[c], A[piv] = A[piv], A[c]
                det = -det
            det = det * A[c][c] % p
            inv = pow(A[c][c], p - 2, p)
            for i in range(c + 1, 161):
                if A[i][c]:
                    fct = A[i][c] * inv % p
                    A[i] = [(x - fct * y) % p for x, y in zip(A[i], A[c])]
        return det % p
    print("C3 rows:", len(rows), "; det mod p (accepted) =", detmod(rows), "(M160: 1036)")
    diff = [(j, v, dict(rows[0]).get(j)) for j, v in row0s if dict(rows[0]).get(j) != v]
    print("C3 singular control: row 0 differs at", diff, "; other columns equal:",
          [j for j, _ in row0s] == [j for j, _ in rows[0]], "; det mod p =", detmod([row0s] + rows[1:]))
    # C6
    c6 = (D / "CertDetC6.lean").read_text()
    b = block(c6, "c6")
    mat = [[zval(x) for x in re.findall(ZRE, r)] for r in re.findall(r"\[((?:" + ZRE + r"(?:, )?)+)\]", field(b, "mat"))]
    print("C6 matrix", mat, "det =", sp.Matrix(mat).det(), "; stored", zval(field(b, "det")))
    line = (ROOT / "swarm/M165/n0.tex").read_text().splitlines()[257]
    print("n0.tex l. 258:", line.strip()[:200])


main()
