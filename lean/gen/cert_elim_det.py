"""M177: data of the witnesses of lean/statements/CertElimDet.md (kinds 7 and 8).

Sources (sha256 recorded in the output and checked here where a reference exists):
- swarm/X89/collision_certificate.txt: N = 0 C8, the polynomials P, Q of positions (1,3,5) and (1,2,3), the printed
  primitive resultants and P(0, g) (X89/collision_certificate.py).
- scratch/M173/minors/minor161_135.json: N = 0 C3's minor of order 161, direction (1,3,5), exported by
  swarm/M173/pilot/export_minors.py from M160's state_minors9.json; its sha256 must equal the one recorded in
  swarm/M173/pilot/gen_sha256.txt (regenerate with `swarm/sw run <ID> swarm/M173/pilot/export_minors.py`).
- swarm/M165/n0.tex l. 258: C6, the 3x3 matrix with determinant -90720.
- swarm/X73/constant_curvature_certificate.py l. 25-27: [90f798f4]'s constant resultant 398856092112 of the top
  parts f, g k^2 of W11, H03 (an eliminant with no variables, r = 0).

Every kernel check is emulated in Python before anything is written (the functions below follow
QS/Defs/CertElim.lean and QS/Defs/CertMinor.lean step by step).

Run: swarm/sw run <ID> lean/gen/cert_elim_det.py
Writes lean/QS/Data/CertElimC8.lean, CertElimX73.lean, CertMinorC3.lean, CertDetC6.lean and prints their sha256.
"""
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "lean" / "QS" / "Data"
X89 = ROOT / "swarm/X89/collision_certificate.txt"
MINOR = ROOT / "scratch/M173/minors/minor161_135.json"
M173SHA = ROOT / "swarm/M173/pilot/gen_sha256.txt"
N0TEX = ROOT / "swarm/M165/n0.tex"
X73 = ROOT / "swarm/X73/constant_curvature_certificate.py"
MERSENNE = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


# ---------------------------------------------------------------- literals

def zlit(c):
    c = int(c)
    return f"Int.ofNat (nat_lit {c})" if c >= 0 else f"Int.negSucc (nat_lit {-c - 1})"


def nlit(n):
    return f"nat_lit {int(n)}"


def zlist(l):
    return "[" + ", ".join(zlit(c) for c in l) + "]"


def cpoly(terms):
    return "[" + ", ".join(f"({zlit(c)}, {nlit(m)})" for c, m in terms) + "]"


# ---------------------------------------------------------------- kind 7: emulation of CertElim.lean

def euclid_res(M, f, g):
    """resLoop: f, g descending lists mod M of lengths m+1, n+1; returns (F, V) or None."""
    m, n = len(f) - 1, len(g) - 1
    F, C = 1, 1
    for _ in range(3 * (m + n) + 3):
        if n == 0:
            return F, C * (pow(g[0] if g else 0, m, M)) % M
        if m == 0:
            return F, C * pow(f[0] if f else 0, n, M) % M
        if m < n:
            f, g, m, n = g, f, n, m
            C = C * (1 if (m * n) % 2 == 0 else M - 1) % M
            continue
        b, a = g[0], f[0]
        F = F * (pow(b, n, M)) % M
        C = C * b * (1 if n % 2 == 0 else M - 1) % M
        ft, gt = f[1:], g[1:]
        new = []
        for i, x in enumerate(ft):
            y = gt[i] if i < len(gt) else None
            new.append((b * x) % M if y is None else (b * x + (M - a) * y) % M)
        f, m = new, m - 1
    return None


def res_at_vals(M, fw, gw, Rw):
    m, n = len(fw) - 1, len(gw) - 1
    c = max([abs(x) for x in fw + gw] + [0])
    if not math.factorial(m + n) * c ** (m + n) + abs(Rw) < M:
        return False
    out = euclid_res(M, [x % M for x in reversed(fw)], [x % M for x in reversed(gw)])
    if out is None:
        return False
    F, V = out
    return math.gcd(F, M) == 1 and V == (Rw % M) * F % M


def digits(code, r):
    return [(code // 256 ** j) % 256 for j in range(r)]


def res_bounds(cert):
    r, f, g = cert["r"], cert["f"], cert["g"]
    m, n = len(f) - 1, len(g) - 1
    df = [0] * r
    dg = [0] * r
    for q in f:
        for _, code in q:
            df = [max(a, b) for a, b in zip(df, digits(code, r))]
    for q in g:
        for _, code in q:
            dg = [max(a, b) for a, b in zip(dg, digits(code, r))]
    return [n * a + m * b for a, b in zip(df, dg)]


def res_head(cert):
    r, f, g = cert["r"], cert["f"], cert["g"]
    if not f or not g:
        return False
    for q in f + g:
        for _, code in q:
            if code >= 256 ** r:
                return False
    Ds = res_bounds(cert)
    for _, e in cert["elim"]:
        if len(e) > len(Ds) or any(x > D for x, D in zip(e, Ds)):
            return False
    return True


def grid(Ds):
    pts = [[]]
    for D in reversed(Ds):
        pts = [[i] + w for i in range(1, D + 2) for w in pts]
    return pts


def eval_at(w, q):
    s = 0
    for c, code in q:
        mono = 1
        for j, a in enumerate(w):
            mono *= a ** ((code // 256 ** j) % 256)
        s += c * mono
    return s


def elim_at(w, R):
    s = 0
    for c, e in R:
        mono = 1
        for j, k in enumerate(e):
            mono *= (w[j] if j < len(w) else 0) ** k
        s += c * mono
    return s


def res_at(cert, w):
    M = 2 ** cert["K"] - 1
    return res_at_vals(M, [eval_at(w, q) for q in cert["f"]], [eval_at(w, q) for q in cert["g"]],
                       cert["content"] * elim_at(w, cert["elim"]))


def res_passes(cert):
    return res_head(cert) and all(res_at(cert, w) for w in grid(res_bounds(cert)))


def choose_K(cert):
    """The smallest Mersenne exponent K whose 2^K - 1 exceeds every point's bound and passes."""
    need = 0
    for w in grid(res_bounds(cert)):
        fw = [eval_at(w, q) for q in cert["f"]]
        gw = [eval_at(w, q) for q in cert["g"]]
        N = len(fw) + len(gw) - 2
        c = max(abs(x) for x in fw + gw)
        need = max(need, math.factorial(N) * c ** N + abs(cert["content"] * elim_at(w, cert["elim"])))
    for K in MERSENNE:
        if 2 ** K - 1 > need:
            cert = dict(cert, K=K)
            if res_passes(cert):
                return K
    raise SystemExit("no K found")


def gcd_loop(p, f, g):
    """gcdLoop: f, g descending mod p, lengths m, n; head of g nonzero."""
    m, n = len(f), len(g)
    for _ in range(2 * (m + n) + 2):
        if m == 0:
            return n == 1
        if f[0] == 0:
            f, m = f[1:], m - 1
            continue
        if m < n:
            f, g, m, n = g, f, n, m
            continue
        b, a = g[0], f[0]
        ft, gt = f[1:], g[1:]
        f = [(b * x) % p if i >= len(gt) else (b * x + (p - a) * gt[i]) % p for i, x in enumerate(ft)]
        m -= 1
    return False


def mul_zl(G, S):
    out = []
    for a in reversed(G):
        prod = [a * s for s in S]
        rest = [0] + out
        out = [(prod[i] if i < len(prod) else 0) + (rest[i] if i < len(rest) else 0)
               for i in range(max(len(prod), len(rest)))]
    return out


def det_mod_p(A, p):
    """The determinant mod p by Gaussian elimination (a second, independent computation)."""
    A = [[x % p for x in r] for r in A]
    n, d = len(A), 1
    for c in range(n):
        k = next((i for i in range(c, n) if A[i][c]), None)
        if k is None:
            return 0
        if k != c:
            A[c], A[k] = A[k], A[c]
            d = -d
        d = d * A[c][c] % p
        inv = pow(A[c][c], -1, p)
        for i in range(c + 1, n):
            if A[i][c]:
                f = A[i][c] * inv % p
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[c])]
    return d % p


def is_prime_td(p):
    return p >= 2 and all(p % d for d in range(2, math.isqrt(p) + 1))


def densify(R):
    out, lo = [], 0
    for c, e in R:
        if len(e) > 1:
            return None
        k = e[0] if e else 0
        if k < lo:
            return None
        out += [0] * (k - lo) + [c]
        lo = k + 1
    return out


def coprime_check(c):
    p = c["p"]
    return (is_prime_td(p) and densify(c["P1"]) == mul_zl(c["G1"], c["S1"])
            and densify(c["P2"]) == mul_zl(c["G2"], c["S2"])
            and len(c["S1"]) > 0 and c["S1"][-1] % p != 0
            and gcd_loop(p, [x % p for x in reversed(c["S2"])], [x % p for x in reversed(c["S1"])]))


# ---------------------------------------------------------------- kind 8: emulation of CertMinor.lean

W, S = 72, 49


def slot_mask(n):
    return ((1 << (W - S)) - 1) * (((1 << (n * W)) - 1) // ((1 << W) - 1))


def comb_pk(p, mu, MQ, a, h, T, PT):
    V = a * T + (2 * p - h) * PT
    Q = ((V * mu) >> S) & MQ
    return V - Q * p


def step_pkr(p, mu, MQ, length, rows):
    out, piv = [], None
    for R in rows:
        h = R >> (length * W)
        T = R & ((1 << (length * W)) - 1)
        if piv is None:
            if h % p == 0:
                out.append(T)
            else:
                piv = (h, T)
        else:
            out.append(T if h % p == 0 else comb_pk(p, mu, MQ, piv[0], h, T, piv[1]))
    return out if piv is not None else None


def pack_minor(c):
    """packMinor: rows of the minor (rowSel) packed, kept columns (not in omitCols) in slots N .. 1, salt in slot 0."""
    p, ncols, omit = c["p"], c["ncols"], c["omitCols"]
    N = ncols - len(omit)
    packed = []
    for k, ri in enumerate(c["rowSel"]):
        row = c["rows"][ri]
        acc, lo = ((k + 1) * 40503) % p, 0
        for col, val in row:
            if not (lo <= col < ncols):
                return None
            if col in omit:
                lo = col + 1
                continue
            cnt = sum(1 for o in omit if o < col)
            acc += (val % p) << ((N - (col - cnt)) * W)
            lo = col + 1
        packed.append(acc)
    return packed


def minor_head(c):
    def asc_below(l, b):
        return all(x < b for x in l) and all(x < y for x, y in zip(l, l[1:]))
    p = c["p"]
    return (32768 < p < 65536 and is_prime_td(p) and asc_below(c["rowSel"], len(c["rows"]))
            and asc_below(c["omitCols"], c["ncols"]) and len(c["rowSel"]) == c["ncols"] - len(c["omitCols"])
            and sum(s for s, _ in c["cps"]) <= len(c["rowSel"]))


def run_steps(p, N, k, length, rows):
    mu, MQ = (1 << S) // p, slot_mask(N + 1)
    for _ in range(k):
        rows = step_pkr(p, mu, MQ, length, rows)
        if rows is None:
            return None
        length -= 1
    return rows


def minor_seg(c, k):
    p, N, cps = c["p"], len(c["rowSel"]), c["cps"]
    length = N - sum(s for s, _ in cps[:k])
    rows = pack_minor(c) if k == 0 else cps[k - 1][1]
    if rows is None:
        return False
    if k < len(cps):
        out = run_steps(p, N, cps[k][0], length, rows)
        return out is not None and out == cps[k][1]
    out = run_steps(p, N, length, length, rows)
    return out == []


def minor_passes(c):
    return minor_head(c) and all(minor_seg(c, k) for k in range(len(c["cps"]) + 1))


def det_check(c):
    mat, d, K = c["mat"], c["det"], c["K"]
    N, M = len(mat), 2 ** c["K"] - 1
    if any(len(r) != N for r in mat):
        return False
    cmax = max([abs(x) for r in mat for x in r] + [0])
    if not math.factorial(N) * cmax ** N + abs(d) < M:
        return False
    rows = [[x % M for x in r] for r in mat]
    F, C = 1, 1
    for s in range(N - 1, -1, -1):
        k = next((i for i, r in enumerate(rows) if r and math.gcd(r[0], M) == 1), None)
        if k is None:
            return False
        a, pt = rows[k][0], rows[k][1:]
        F = F * pow(a, s, M) * (1 if k % 2 == 0 else M - 1) % M
        C = C * a % M
        rows = [[(a * x + (M - r[0]) * y) % M for x, y in zip(r[1:], pt)] for i, r in enumerate(rows) if i != k]
    return rows == [] and math.gcd(F, M) == 1 and C == (d % M) * F % M


# ---------------------------------------------------------------- sources

def parse_x89():
    text = X89.read_text()
    g = sp.Symbol("g")
    blocks = {}
    for pos in ("(1, 3, 5)", "(1, 2, 3)"):
        start = text.index(f"k=0, position {pos}")
        block = text[start:].splitlines()
        i = block.index("coefficients P, degrees Y=0..4")
        Pc = [sp.Poly(sp.sympify(block[i + 1 + j]), g) for j in range(5)]
        i = block.index("coefficients Q, degrees Y=0..3")
        Qc = [sp.Poly(sp.sympify(block[i + 1 + j]), g) for j in range(4)]
        head = block[1]
        m = re.match(r"P\(0,g\) = (.*) ; resultant = (.*)$", head)
        guard0 = sp.Poly(sp.sympify(m.group(1)), g)
        printed = sp.Poly(sp.sympify(m.group(2)), g)
        blocks[pos] = (Pc, Qc, guard0, printed)
    return g, blocks


def kind7():
    g, blocks = parse_x89()
    Y = sp.Symbol("Y")
    out = {}
    for pos, (Pc, Qc, guard0, printed) in blocks.items():
        P = sum(c.as_expr() * Y ** j for j, c in enumerate(Pc))
        Q = sum(c.as_expr() * Y ** j for j, c in enumerate(Qc))
        assert sp.Poly(P, Y).degree() == 4 and sp.Poly(Q, Y).degree() == 3
        assert sp.expand(P.subs(Y, 0) - guard0.as_expr()) == 0
        res = sp.Poly(sp.resultant(P, Q, Y), g)
        cont, prim = res.primitive()
        assert prim == printed or prim == -printed, "primitive resultant differs from X89's print"
        if prim == -printed:
            cont, prim = -cont, -prim
        out[pos] = dict(Pc=Pc, Qc=Qc, guard0=guard0, res=res, content=int(cont), prim=prim)
    return g, out


def asc(poly, n=None):
    """Ascending integer coefficient list of a sympy Poly in one variable."""
    cs = [int(c) for c in reversed(poly.all_coeffs())]
    return cs


def cpoly_of(poly):
    """A univariate integer polynomial in g as a certificate polynomial in x_0 (code = exponent < 256)."""
    terms = [(int(c), int(m[0])) for m, c in poly.terms() if c != 0]
    assert all(e < 256 for _, e in terms)
    return sorted(terms, key=lambda t: t[1])


def main():
    srcs = {"swarm/X89/collision_certificate.txt": sha(X89), "swarm/M165/n0.tex": sha(N0TEX),
            "swarm/X73/constant_curvature_certificate.py": sha(X73),
            "scratch/M173/minors/minor161_135.json": sha(MINOR)}
    recorded = {ln.split()[1]: ln.split()[0] for ln in M173SHA.read_text().splitlines()
                if ln and not ln.startswith("#")}
    assert recorded["minors/minor161_135.json"] == srcs["scratch/M173/minors/minor161_135.json"], \
        "minor161_135.json differs from M173's recorded sha256"

    # ---- kind 7a: Res_Y(P, Q) at position (1,3,5)
    g, k7 = kind7()
    d = k7["(1, 3, 5)"]
    res = dict(r=1, f=[cpoly_of(c) for c in d["Pc"]], g=[cpoly_of(c) for c in d["Qc"]], content=d["content"],
               elim=[(c, [i]) for i, c in enumerate(asc(d["prim"])) if c != 0], K=0)
    res["K"] = choose_K(res)
    assert res_passes(res)
    Ds = res_bounds(res)
    assert Ds == [24], Ds
    ctl = dict(res, elim=[(c + (1 if i == 0 else 0), e) for i, (c, e) in enumerate(res["elim"])])
    assert not res_passes(ctl) and not res_at(ctl, [1])
    # ---- kind 7b: gcd of the two full guards is g^2
    full = {pos: (k7[pos]["prim"] * k7[pos]["guard0"]) for pos in k7}
    P1, P2 = asc(full["(1, 3, 5)"]), asc(full["(1, 2, 3)"])
    assert sp.gcd(full["(1, 3, 5)"], full["(1, 2, 3)"]).monic() == sp.Poly(g ** 2, g, domain="QQ")
    G = [0, 0, 1]
    S1, S2 = P1[2:], P2[2:]
    assert P1[:2] == [0, 0] and P2[:2] == [0, 0]
    elim1 = [(c, [i]) for i, c in enumerate(P1) if c != 0]
    elim2 = [(c, [i]) for i, c in enumerate(P2) if c != 0]
    cop = dict(p=65521, P1=elim1, P2=elim2, G1=G, G2=G, S1=S1, S2=S2)
    assert coprime_check(cop)
    cop_coef = dict(cop, S2=[S2[0] + 1] + S2[1:])
    cop_pair = dict(cop, P2=elim1, S2=S1)
    assert not coprime_check(cop_coef) and not coprime_check(cop_pair)

    # ---- kind 7a with r = 0: [90f798f4], Res_v(f, g k^2) = 398856092112 (X73)
    src = X73.read_text()
    v = sp.Symbol("v")
    fx = sp.sympify(re.search(r"equal\(f,(.*)\)\n", src).group(1))
    gx = sp.sympify(re.search(r"equal\(g\*k\*\*2,(.*)\)\n", src).group(1))
    rx = int(re.search(r"equal\(sp\.resultant\(f,g\*k\*\*2,v\),(\d+)\)", src).group(1))
    assert sp.resultant(fx, gx, v) == rx == 398856092112
    fP, hP = sp.Poly(fx, v), sp.Poly(-24 * gx, v)      # g k^2 = -h / 24 with h integral
    assert hP.degree() == 4 and fP.degree() == 3 and all(c.is_integer for c in hP.all_coeffs())
    resh = int(sp.resultant(fx, -24 * gx, v))
    assert resh == (-24) ** 3 * rx                       # Res(f, c h) = c^deg f Res(f, h)
    const = dict(r=0, f=[[(int(c), 0)] if c else [] for c in asc(fP)], g=[[(int(c), 0)] if c else [] for c in asc(hP)],
                 content=1, elim=[(resh, [])], K=0)
    const["K"] = choose_K(const)
    assert res_passes(const) and grid(res_bounds(const)) == [[]]
    const_ctl = dict(const, elim=[(resh + 1, [])])
    assert not res_passes(const_ctl)

    # ---- kind 8a: C3 minor 161 (1,3,5)
    data = json.loads(MINOR.read_text())
    A = data["matrix"]
    N = data["order"]
    p = 65521
    rows = [[(j, int(x)) for j, x in enumerate(r) if x] for r in A]
    base = dict(p=p, ncols=N, rows=rows, rowSel=list(range(N)), omitCols=[], cps=[])
    assert minor_passes(base)
    cut = 80
    cp_rows = run_steps(p, N, cut, N, pack_minor(base))
    minor = dict(base, cps=[(cut, cp_rows)])
    assert minor_passes(minor)
    # control 1: one entry changed so that the minor is singular mod p (one segment)
    det_p = det_mod_p(A, p)
    assert det_p == data["det_mod_65521"] and det_p != 0
    i0, j0 = 0, rows[0][0][0]
    minor_ij = [[A[i][j] for j in range(N) if j != j0] for i in range(N) if i != i0]
    cof = (-1) ** (i0 + j0) * det_mod_p(minor_ij, p) % p
    assert cof != 0
    delta = (-det_p * pow(cof, -1, p)) % p
    if delta > p // 2:
        delta -= p
    sing_rows = [list(r) for r in rows]
    sing_rows[i0][0] = (j0, sing_rows[i0][0][1] + delta)
    singular = dict(base, rows=sing_rows)
    assert not minor_seg(singular, 0)
    assert det_mod_p([[x for _, x in sorted(dict(r).items())] if False else
                      [dict(r).get(j, 0) for j in range(N)] for r in sing_rows], p) == 0
    # control 2: one checkpoint datum changed (its first row plus 1, the salt slot)
    badcp = dict(minor, cps=[(cut, [cp_rows[0] + 1] + cp_rows[1:])])
    assert not minor_seg(badcp, 0)

    # ---- kind 8b: C6 3x3, det -90720
    tex = N0TEX.read_text().splitlines()
    line = tex[257]
    m = re.search(r"\\begin\{smallmatrix\}(.*?)\\end\{smallmatrix\}\\right\)\$, determinant \$(-?\d+)\$", line)
    mat = [[int(x) for x in row.split("&")] for row in m.group(1).split("\\\\")]
    dval = int(m.group(2))
    assert sp.Matrix(mat).det() == dval == -90720
    K6 = next(K for K in MERSENNE if det_check(dict(K=K, mat=mat, det=dval)))
    c6 = dict(K=K6, mat=mat, det=dval)
    c6_ctl = dict(c6, det=dval - 1)
    assert det_check(c6) and not det_check(c6_ctl)

    head = "\n".join(f"-- sha256 {k} {v}" for k, v in srcs.items())

    def header(imports, doc, ns):
        return (f"module\n\n-- Generated by lean/gen/cert_elim_det.py (M177); do not edit.\n{head}\n\n"
                + "".join(f"public import {i}\n" for i in imports)
                + f"\n/-! {doc} -/\n\n@[expose] public section\n\nnamespace {ns}\n\nnoncomputable section\n\n")

    footer = lambda ns: f"\nend\n\nend {ns}\n"

    # ---------- CertElimC8.lean
    ns = "QS.Cert.Data.C8"

    def rescert(name, c, doc):
        fl = ",\n    ".join(cpoly(q) for q in c["f"])
        gl = ",\n    ".join(cpoly(q) for q in c["g"])
        el = ",\n    ".join(f"({zlit(cc)}, [{', '.join(nlit(x) for x in e)}])" for cc, e in c["elim"])
        return (f"/-- {doc} -/\ndef {name} : ResCert where\n  r := {c['r']}\n  f := [{fl}]\n  g := [{gl}]\n"
                f"  content := {zlit(c['content'])}\n  elim := [{el}]\n  K := {c['K']}\n\n")

    def elimlit(R):
        return "[" + ",\n    ".join(f"({zlit(cc)}, [{', '.join(nlit(x) for x in e)}])" for cc, e in R) + "]"

    def copcert(name, c, doc):
        fields = "".join(f"  {k} := {elimlit(c[k])}\n" for k in ("P1", "P2"))
        fields += "".join(f"  {k} := {zlist(c[k])}\n" for k in ("G1", "G2", "S1", "S2"))
        return f"/-- {doc} -/\ndef {name} : CoprimeCert where\n  p := {c['p']}\n{fields}\n"

    body = header(["QS.Defs.CertElim"],
                  "N = 0 C8 (X89, `collision_certificate.txt`): the resultant in Y of P (degree 4) and Q (degree 3), "
                  "position (1,3,5), coefficients in ℤ[g] as certificate polynomials in x₀ = g; and the gcd g² of "
                  "the two full guards (primitive resultant times P(0, g)), positions (1,3,5) and (1,2,3).",
                  "QS.Cert.Data.C8")
    body = body.replace("namespace QS.Cert.Data.C8\n", "namespace QS.Cert.Data.C8\n\nopen QS.Cert\n")
    body += rescert("res135", res, "Res_Y(P, Q) at position (1,3,5) = content · (X89's printed primitive resultant).")
    body += rescert("res135_control", ctl, "The same with the constant coefficient of the eliminant changed by 1.")
    body += copcert("gcd", cop, "The full guards P₁ (position (1,3,5)) and P₂ (position (1,2,3)), G₁ = G₂ = g², "
                    "S_i = P_i / g², checked mod 65521.")
    body += copcert("gcd_control_coef", cop_coef, "The same with the constant coefficient of S₂ changed by 1.")
    body += copcert("gcd_control_pair", cop_pair, "The same with the second pair replaced by the first (S₂ = S₁).")
    body += footer(ns)
    (OUT / "CertElimC8.lean").write_text(body)

    # ---------- CertElimX73.lean
    ns = "QS.Cert.Data.X73"
    body = header(["QS.Defs.CertElim"],
                  "[90f798f4] (X73, `constant_curvature_certificate.py` l. 25-27): the top parts f = 2(3v³+26v²+8v+152) "
                  "of W11 and g k² = -h/24, h = v⁴-57v³-1362v²-52v+552, of H03; Res_v(f, g k²) = 398856092112, so "
                  f"Res_v(f, h) = (-24)³ · 398856092112 = {resh}: an eliminant with no variables (r = 0).",
                  ns)
    body = body.replace(f"namespace {ns}\n", f"namespace {ns}\n\nopen QS.Cert\n")
    body += rescert("resConst", const, "Res_v(f, h) = (-24)³ · 398856092112, as a constant eliminant (r = 0).")
    body += rescert("resConst_control", const_ctl, "The same with the constant changed by 1.")
    body += footer(ns)
    (OUT / "CertElimX73.lean").write_text(body)

    # ---------- CertMinorC3.lean
    def rows_lit(rs):
        return "[" + ",\n    ".join("[" + ", ".join(f"({nlit(j)}, {zlit(x)})" for j, x in r) + "]" for r in rs) + "]"

    def nats(l):
        return "[" + ",\n    ".join(nlit(x) for x in l) + "]"

    body = header(["QS.Defs.CertMinor"],
                  "N = 0 C3 (M160): the minor of order 161, direction (1,3,5), as exported by M173 "
                  "(`swarm/M173/pilot/export_minors.py`), its determinant nonzero mod 65521 (residue "
                  f"{det_p}); a checkpoint after {cut} steps; two controls.", "QS.Cert.Data.C3")
    body = body.replace("namespace QS.Cert.Data.C3\n", "namespace QS.Cert.Data.C3\n\nopen QS.Cert\n")
    body += f"/-- The sparse rows of the minor of order 161. -/\ndef rows161 : List (List (ℕ × ℤ)) :=\n  {rows_lit(rows)}\n\n"
    body += f"/-- The packed rows after {cut} steps (salted, 72-bit slots). -/\ndef cp80 : List ℕ :=\n  {nats(cp_rows)}\n\n"
    body += (f"/-- The minor, all rows and columns, in two segments. -/\ndef minor161 : MinorCert where\n"
             f"  p := {p}\n  ncols := {N}\n  rows := rows161\n  rowSel := List.range {N}\n  omitCols := []\n"
             f"  cps := [({cut}, cp80)]\n\n")
    body += (f"/-- Row {i0} of the minor with its entry in column {j0} changed by {delta}, so that the minor is "
             f"singular mod {p}. -/\ndef row0_singular : List (ℕ × ℤ) :=\n  {rows_lit([sing_rows[i0]])[1:-1]}\n\n")
    body += (f"/-- Control: the singular minor, one segment. -/\ndef minor161_singular : MinorCert where\n"
             f"  p := {p}\n  ncols := {N}\n  rows := row0_singular :: rows161.tail\n  rowSel := List.range {N}\n"
             f"  omitCols := []\n  cps := []\n\n")
    body += (f"/-- Control: the checkpoint with its first row plus 1. -/\ndef minor161_badcp : MinorCert where\n"
             f"  p := {p}\n  ncols := {N}\n  rows := rows161\n  rowSel := List.range {N}\n  omitCols := []\n"
             f"  cps := [({cut}, ({nlit(cp_rows[0] + 1)}) :: cp80.tail)]\n")
    body += footer("QS.Cert.Data.C3")
    (OUT / "CertMinorC3.lean").write_text(body)

    # ---------- CertDetC6.lean
    def detcert(name, c, doc):
        m_ = "[" + ", ".join(zlist(r) for r in c["mat"]) + "]"
        return f"/-- {doc} -/\ndef {name} : DetCert where\n  K := {c['K']}\n  mat := {m_}\n  det := {zlit(c['det'])}\n\n"

    body = header(["QS.Defs.CertMinor"],
                  "N = 0 C6 (M165 `n0.tex` l. 258): the 3 × 3 pivot matrix with determinant -90720.",
                  "QS.Cert.Data.C6")
    body = body.replace("namespace QS.Cert.Data.C6\n", "namespace QS.Cert.Data.C6\n\nopen QS.Cert\n")
    body += detcert("c6", c6, "C6 with its determinant -90720.")
    body += detcert("c6_control", c6_ctl, "C6 with the claimed determinant -90721.")
    body += footer("QS.Cert.Data.C6")
    (OUT / "CertDetC6.lean").write_text(body)

    for name in ("CertElimC8.lean", "CertElimX73.lean", "CertMinorC3.lean", "CertDetC6.lean"):
        path = OUT / name
        print(name, path.stat().st_size, "bytes, sha256", sha(path))
    print("K (X73 constant) =", const["K"], "; K (resultant) =", res["K"], "points", len(grid(Ds)), "; K (C6) =", K6, "; minor det mod p =", det_p,
          "; control delta =", delta, "at", (i0, j0))
    for k, v in srcs.items():
        print("source", k, v)


if __name__ == "__main__":
    sys.set_int_max_str_digits(0)
    main()
