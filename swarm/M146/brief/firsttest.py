"""M146 brief writer, first test: invariant surfaces over a position curve, by the velocity boundary.

Setting: the chart (t, c, d, a, u, v, e) with D and the eight rows of swarm/M146/attach/rows/ (exact, from X88).
Let S be an irreducible D-invariant surface on which t varies and whose position image B = closure of (t, c, d)(S) is
a curve. Over the generic point of B the velocities (Dt, Dc, Dd) lie on the tangent line of B, so (a, u, v) lie on an
affine line l_P (X88 (1)), and e is algebraic over them (Xi_4, coefficient of e^2 is -16 c d t^2). The fibre is a
curve, so its (a, u, v)-image is dense in l_P and its projective closure contains the point at infinity of l_P, which
has a != 0 (the a-component of the direction is -dt/(2t) != 0). By X88 (6) (the boundary at a != 0, at every
position) that point is (u/a, v/a) = (Y, 0) or (0, Y), Y = (omF - 4)/(12 t c d). Hence along B either
  case 1: d = d0 constant and c = c0 + k/t, k = (omF - 4)/(24 d0);   or
  case 2: c = c0 constant and d = d0 + k/t, k = (omF - 4)/(24 c0).
In case 1, Dd = 0 and D(c - k/t) = 0 give v = V, u = U as functions of (t, a); then Du = A + e - u^2 = D(U) gives
e = E1(t, a), and Dv = A - e - v^2 = D(V) gives e = E2(t, a). S is the graph e = E1 over the (t, a)-plane, so every
remaining condition is an identity in (t, a): E1 = E2, De = D(E1), and the eight rows. Their coefficients form a
polynomial system in the constants (c0, d0, k, dl and the profiles, omF = 4 + 24 k d0). This script builds the system
and decides it in Singular with d0 dl != 0 (and separately with hF != 0).

Usage: firsttest.py 1|2 [nrows]   (case; nrows = number of rows R0.. used, default 8; -1: only E1 = E2)
"""
import subprocess
import sys
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
ATT = ROOT / "swarm/M146/attach/rows"
OUTDIR = ROOT / "swarm/M146/brief"
PROF = ("hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG")
CH = ("t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e", "dl") + PROF
RC = fmpq_mpoly_ctx.get(CH)
CONSTS = ("c0", "d0", "k", "dl", "hF", "hFF", "omG", "lFF", "lFG", "lGG", "hFFF", "hFFFF", "mFFF", "mFFG", "mFGG",
          "mGGG")
SN = ("t", "ti", "a", "W", "d0i") + CONSTS
RS = fmpq_mpoly_ctx.get(SN)
G = dict(zip(SN, RS.gens()))
IX = {n: i for i, n in enumerate(SN)}
ROWS = ("R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")


def parse(path):
    out = {}
    idx = {n: i for i, n in enumerate(CH)}
    for line in path.read_text().splitlines():
        if line.startswith("//") or not line.strip():
            continue
        lhs, rhs = line.split(" = ", 1)
        acc = defaultdict(fmpq)
        s = rhs.rstrip(";")
        i = 0
        while i < len(s):
            j = i + 1
            while j < len(s) and s[j] not in "+-":
                j += 1
            tok, i = s[i:j], j
            sign = -1 if tok[0] == "-" else 1
            co = Fraction(sign)
            ex = [0] * len(CH)
            for f in tok.lstrip("+-").split("*"):
                if f[0].isdigit():
                    co *= Fraction(f)
                else:
                    k, _, e = f.partition("^")
                    ex[idx[k]] += int(e) if e else 1
            acc[tuple(ex)] += fmpq(co.numerator, co.denominator)
        out[lhs.replace("poly ", "").strip()] = RC.from_dict({k: v for k, v in acc.items() if v})
    return out


def norm(f):
    """t*ti = 1, d0*d0i = 1."""
    out = defaultdict(fmpq)
    pairs = ((IX["t"], IX["ti"]), (IX["d0"], IX["d0i"]))
    for ex, co in zip(f.monoms(), f.coeffs()):
        ex = list(ex)
        for i, j in pairs:
            m = min(ex[i], ex[j])
            ex[i] -= m
            ex[j] -= m
        out[tuple(ex)] += co
    return RS.from_dict({k: v for k, v in out.items() if v})


def setup(case):
    t, ti, a, W, d0i, c0, d0, k, dl = (G[n] for n in ("t", "ti", "a", "W", "d0i", "c0", "d0", "k", "dl"))
    hF = G["hF"]
    omF = 4 + 24 * k * d0
    if case == 1:
        c, ci, d, di = c0 + k * ti, t * W, d0, d0i          # W = 1/(c0 t + k)
        cm = c0 * t + k                                     # W * cm = 1
    else:
        c, ci, d, di = d0, d0i, c0 + k * ti, t * W          # mirror: d moves, c = d0 constant
        cm = c0 * t + k
        omF = 4 + 24 * k * d0                               # k = (omF - 4)/(24 c) with c = d0 here
    sigma = dl * t + 2 * (c - d)
    Dt = norm(t * (2 * (c + d - a) - dl * t))
    Da = norm(hF - a * a - 2 * dl * t * c)
    DW = norm(-W * W * c0 * Dt)
    Dti = norm(-ti * ti * Dt)
    der = {IX["t"]: Dt, IX["ti"]: Dti, IX["a"]: Da, IX["W"]: DW}

    def D(f):
        out = RS.constant(0)
        for i, val in der.items():
            df = f.derivative(i)
            if not df.is_zero():
                out += df * val
        return norm(out)

    if case == 1:
        V = sigma                                           # Dd = d (v - sigma) = 0
        U = norm(-sigma - k * W * (2 * (c + d - a) - dl * t))   # D(c - k/t) = 0
    else:
        U = -sigma                                          # Dc = c (u + sigma) = 0
        V = norm(sigma - k * W * (2 * (c + d - a) - dl * t))    # D(d - k/t) = 0, Dd = d (v - sigma)
    U, V = norm(U), norm(V)
    sub = {"t": t, "ti": ti, "c": norm(c), "ci": ci, "d": d, "di": di, "a": a, "u": U, "v": V, "e": None,
           "dl": dl, "omF": omF}
    for p in PROF:
        sub.setdefault(p, G[p] if p in G else None)
    return D, U, V, sub, cm


def compose(f, sub):
    args = [sub[n] if sub[n] is not None else RS.constant(0) for n in CH]
    return norm(f.compose(*args, ctx=RS))


def clear(P, cm):
    """Multiply out W = 1/cm and the inverses; return the polynomial in (t, a) with constant coefficients."""
    iw, it, idi = IX["W"], IX["ti"], IX["d0i"]
    if P.is_zero():
        return P
    m = P.degrees()[iw]
    parts = defaultdict(lambda: RS.constant(0))
    for ex, co in zip(P.monoms(), P.coeffs()):
        j = ex[iw]
        e2 = list(ex)
        e2[iw] = 0
        parts[j] += RS.from_dict({tuple(e2): co})
    out = RS.constant(0)
    for j, pj in parts.items():
        out += pj * cm ** (m - j)
    out = norm(out)
    mt = out.degrees()[it]
    md = out.degrees()[idi]
    out = norm(out * G["t"] ** mt * G["d0"] ** md)
    assert out.degrees()[it] == 0 and out.degrees()[idi] == 0
    return out


def coefficients(P):
    """Coefficients of P as a polynomial in t, a: polynomials in the constants (as strings)."""
    it, ia = IX["t"], IX["a"]
    acc = defaultdict(lambda: RS.constant(0))
    for ex, co in zip(P.monoms(), P.coeffs()):
        key = (ex[it], ex[ia])
        e2 = list(ex)
        e2[it] = e2[ia] = 0
        acc[key] += RS.from_dict({tuple(e2): co})
    return [str(v).replace("**", "^") for v in acc.values() if not v.is_zero()]


def singular(gens, sat, label):
    ring = "ring r = 0, (" + ",".join(CONSTS) + "), dp;"
    body = "ideal I = " + ",\n".join(gens) + ";\n"
    script = (f'{ring}\noption(redSB);\n{body}LIB "elim.lib";\ndef L = sat(I, {sat});\n'
              'ideal J; if (typeof(L) == "list") { J = L[1]; } else { J = L; }\n'
              'ideal S = std(J);\n"dim", dim(S); "size", size(S);\nif (size(S) <= 12) { S; }\n"END";\nquit;\n')
    (OUTDIR / f"firsttest_{label}.sing").write_text(script)
    p = subprocess.run(["Singular", "-q"], input=script, text=True, capture_output=True, timeout=3000)
    out = p.stdout
    if p.returncode or "END" not in out or "error" in (out + p.stderr).lower():
        print("SINGULAR FAILED", label, out[-2000:], p.stderr[-2000:])
        sys.exit(3)
    return out


def main():
    case = int(sys.argv[1])
    nrows = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    t0 = time.time()
    data = parse(ATT / "field.txt")
    rows = parse(ATT / "rows_chart.txt")
    D, U, V, sub, cm = setup(case)
    A = compose(data["A"], sub)
    E1 = norm(D(U) + U * U - A)
    E2 = norm(A - V * V - D(V))
    sub["e"] = E1
    conds = {"E1-E2": norm(E1 - E2)}
    if nrows >= 0:   # nrows = -1: only E1 = E2 (a control: it alone has solutions with c0 != 0)
        conds["De"] = norm(compose(data["D_e"], sub) - D(E1))
    print(f"case {case}: E1 {len(E1)} terms, conditions built {time.time()-t0:.1f}s", flush=True)
    for name in ROWS[:max(nrows, 0)]:
        conds[name] = compose(rows[name], sub)
        print(f"  {name}: {len(conds[name])} terms  {time.time()-t0:.1f}s", flush=True)
    gens = []
    for name, P in conds.items():
        cs = coefficients(clear(P, cm))
        print(f"  {name}: {len(cs)} coefficient equations", flush=True)
        gens += cs
    gens = sorted(set(gens), key=len)
    print(f"{len(gens)} equations in the constants; deciding in Singular  {time.time()-t0:.1f}s", flush=True)
    for label, sat in ((f"case{case}_d0dl", "d0*dl"), (f"case{case}_d0dlhF", "d0*dl*hF")):
        out = singular(gens, sat, label)
        print(f"--- {label} (saturated by {sat}):\n{out.strip()}", flush=True)
    print(f"done {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
