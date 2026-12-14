"""Generate `QS/Data/AngularEightData.lean`: one exact eight-row determinant of X155 at one jet (M197).

Run from the repository root:
    swarm/sw run <ID> lean-pressure/gen/angular_eight.py [--case "('ordinary',0,3,2,-1)"] [--emit]

Inputs are X155's own: `swarm/X155/check_det.py` is imported unchanged and its `geometry`, `full_rows` and
`predicted` produce the jets, the eight constraint rows C_0..C_7 of (16) in the coordinate convention of that
script (d/dtheta, e_new, s_new, w_new) and the two 4 x 4 factors. At the jet (x = 0, theta = 0) every row
entry is a polynomial in D with rational coefficients. Row i is written as (integer polynomials) / d_i with
d_i the least common denominator of the row. The determinant of the integer matrix is computed here twice,
by X155's fraction-free elimination and independently by sympy's Berkowitz algorithm over QQ[D], and must
agree; Lean recomputes it in the kernel.

The file also records, for the factored side, the jet values entering X155 (17)-(18) (beta, A chi, B_0,
J, f, S-hat, m), the angular scale factor a, and the 4 x 4 slow matrix of the second factor.
"""
import argparse
import hashlib
import importlib.util
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "swarm/X155/check_det.py"
OUT = ROOT / "lean-pressure/QS/Data/AngularEightData.lean"
OUT2 = ROOT / "lean-pressure/QS/Data/AngularEightMinors.lean"
OUT3 = ROOT / "lean-pressure/QS/Data/AngularEightJets.lean"
OUT4 = ROOT / "lean-pressure/QS/Data/AngularEightLead.lean"
# Row and column weights of the truncated route (columns y d u e s w h r); see `main`.
RW = [1, 0, 0, 0, 0, 1, 1, 2]
CW = [4, 3, 3, 3, 0, 0, 2, 1]
ME = Path(__file__).resolve()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_x155():
    spec = importlib.util.spec_from_file_location("x155_check_det", SRC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lean_int(z):
    z = int(z)
    return f"Int.ofNat (nat_lit {z})" if z >= 0 else f"Int.negSucc (nat_lit {-z - 1})"


def lean_intlist(l):
    return "[" + ", ".join(lean_int(z) for z in l) + "]"


def lean_rat(q):
    p, d = int(q.p), int(q.q)
    return f"({p} : ℚ)" if d == 1 else f"(({p} : ℚ) / {d})"


def ints_of(poly, den):
    """Integer coefficient list (low to high, no trailing zeros) of den * poly."""
    cs = [c * den for c in poly.coeffs()] if poly != 0 else []
    out = []
    for c in cs:
        assert c.q == 1, "row denominator does not clear the row"
        out.append(int(c.p))
    while out and out[-1] == 0:
        out.pop()
    return out


def sympy_det(rows_int):
    """Independent control: sympy's DomainMatrix determinant over ZZ[D] (its own Bareiss), from the
    integer rows. A different implementation from X155's elimination over Q[D]."""
    import sympy
    from sympy.polys.matrices import DomainMatrix
    D = sympy.symbols("D")
    K = sympy.ZZ[D]
    M = DomainMatrix([[K.from_sympy(sum(c * D**k for k, c in enumerate(rows_int[i][j]))) for j in range(8)]
                      for i in range(8)], (8, 8), K)
    det = K.to_sympy(M.det())
    coeffs = sympy.Poly(det, D).all_coeffs()[::-1]
    return [int(c) for c in coeffs]


def minor_levels(rows_int):
    """Levels 1..8 of trailing minors: level k maps each sorted k-subset cs of columns to the determinant
    of rows 8-k..7 on cs, by one Laplace step along row 8-k (the same step the Lean check replays)."""
    from itertools import combinations
    from flint import fmpz_poly
    A = [[fmpz_poly(p) for p in r] for r in rows_int]
    prev = {(): fmpz_poly([1])}
    levels = []
    for k in range(8):
        row = 7 - k
        cur = {}
        for cs in combinations(range(8), k + 1):
            v = fmpz_poly([])
            for j in range(k + 1):
                sub = cs[:j] + cs[j + 1:]
                term = A[row][cs[j]] * prev[sub]
                v = v + term if j % 2 == 0 else v - term
            cur[cs] = v
        levels.append(cur)
        prev = cur
    return levels


def level_hints(levels):
    """For level k+1 (in emitted order), entry cs: the positions in level k of its k+1 sub-minors
    cs without its j-th column (level 0 is the single empty minor). Hints are untrusted: the Lean check
    `tableOkH` compares the column list found at each position and fails otherwise."""
    prev_keys = [()]
    out = []
    for lev in levels:
        pos = {cs: i for i, cs in enumerate(prev_keys)}
        out.append([[pos[cs[:j] + cs[j + 1:]] for j in range(len(cs))] for cs in lev])
        prev_keys = list(lev)
    return out


def lean_hints(hints, name, what):
    body = ",\n   ".join("[" + ", ".join("[" + ", ".join(f"nat_lit {h}" for h in e) + "]" for e in lev) + "]"
                         for lev in hints)
    return (f"/-- Positions of the sub-minors of every entry of {what} in the previous level "
            f"(untrusted hints for `tableOkH`). -/\ndef {name} : List (List (List ℕ)) :=\n  [{body}]\n")


def closed_system(cd, a, b, l, rho, A):
    """X155 `full_rows` up to the point where the row C_0 and the matrix M exist (copied verbatim from
    swarm/X155/check_det.py, `full_rows`, lines 129-158). Returns (C, M); the caller checks that the
    recursion C <- C.dt() + C.replace(M) reproduces `cd.full_rows` exactly."""
    J, D = cd.J, cd.D
    y, d, u, e, s, w, h, r = cd.y, cd.d, cd.u, cd.e, cd.s, cd.w, cd.h, cd.r
    L = A / b
    pitch = a * L / (rho * rho)
    f = y - L * u
    Gpp = 2 * rho * (rho.dx() * d / l + rho.dt() * f / a + rho * D * u)
    ut = (-a * D * f - pitch * Gpp) / (rho * rho)
    ft = -d * a.dx() / l - pitch * (rho * rho * ut + a * D * f) / (2 * a)
    yt = ft + L * ut + L.dt() * u
    ht = -pitch * D * h
    yx = (f * a.dx() - l * e + d * l.dt() - pitch * l * D * d - a * h / b) / a + L.dx() * u
    dx = -(a.dx() / a + rho.dx() / rho) * d - l / a * (ft + (l.dt() / l + rho.dt() / rho) * f) - l * D * u
    pure_x = [yx, dx, s]
    pure_t = [yt, e, ut]
    et = (yt.dx() + yt.replace(pure_x) - yx.dt() - yx.replace(pure_t) - yx.coeff(7) * ht) / yx.coeff(4)
    ex = dx.dt() + dx.replace(pure_t)
    st = ut.dx() + ut.replace(pure_x)
    qu = -a / (b * rho * rho) * D + 2 * L / (b * rho * rho) * rho.dt() / rho
    wt = ht.dx() - a / (b * rho * rho) * D * r + A * (st.dx() + st.replace(pure_x + [ex])) + st.coeff(5) * w + \
        (st.coeff(7) - qu) * r
    rt = A * ht.dx() - pitch * D * r
    M = [yt, e, ut, et, st, wt, ht, rt]
    C = et.dx() + et.replace(pure_x + [ex]) + et.coeff(7) * w - ex.dt() - ex.replace(M)
    return C, M


def theta_jet(row, j, order):
    """Entry j (1..8) of a linear form at flux order 0: its theta-coefficients 0..order, each a
    rational polynomial in D (list of fmpq, low to high)."""
    from flint import fmpq
    out = []
    for k in range(order + 1):
        terms = {p: ser for (i, p, l), ser in row.v.items() if i == 0 and l == j}
        if terms:
            assert min(ser.prec for ser in terms.values()) > k
        deg = max(terms, default=-1)
        out.append([fmpq(terms[p][k]) if p in terms else fmpq(0) for p in range(deg + 1)])
    return out


def poly_ints(p):
    out = [int(c) for c in p.coeffs()]
    while out and out[-1] == 0:
        out.pop()
    return out


def lint64(ints):
    """Low-64-bit lint (lean/README.md, Data): literals >= 2^64 and collisions of their low 64 bits."""
    big = [abs(z) for z in ints if abs(z) >= 2**64]
    lows = {}
    for z in big:
        lows[z % 2**64] = lows.get(z % 2**64, 0) + 1
    worst = max(lows.values(), default=0)
    v2 = max(((z & -z).bit_length() - 1 for z in big), default=0)
    return len(ints), len(big), worst, v2, max((abs(z).bit_length() for z in ints), default=0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", default="('ordinary',0,3,2,-1)")
    ap.add_argument("--emit", action="store_true")
    args = ap.parse_args()
    case = tuple(eval(args.case))
    assert case[0] == "ordinary", "only flux order zero is encoded here"
    cd = load_x155()
    print("Taylor caps x,t (inclusive)", cd.XCAP, cd.ctx.cap - 1)
    jets = cd.geometry(*case)
    a, b, l, rho, A = jets
    rows = cd.full_rows(*jets)
    R = [[row.entry(j) for j in range(1, 9)] for row in rows]
    dens = []
    rows_int = []
    for r in R:
        den = 1
        for p in r:
            for c in p.coeffs():
                den = math.lcm(den, int(c.q))
        dens.append(den)
        rows_int.append([ints_of(p, den) for p in r])
    # X155's own determinant (fraction-free elimination over Q[D]) and its prediction.
    det_q = cd.determinant(R)
    lead = cd.predicted(*jets)
    prod_den = math.prod(dens)
    det_int = ints_of(det_q, prod_den)
    assert det_q.degree() == 21 and det_q[21] == lead and lead != 0
    # Independent control: Berkowitz over QQ[D] on the integer rows.
    det_b = sympy_det(rows_int)
    assert det_b == det_int, "Berkowitz and X155's elimination disagree"
    print("determinant: degree", det_q.degree(), "coefficients", len(det_int),
          "max bits", max(abs(z).bit_length() for z in det_int))
    # The closed-system input (C_0, M) at flux order 0 and its theta-jets; the recursion of (16) must
    # reproduce X155's rows exactly.
    C0, Ms = closed_system(cd, *jets)
    rec = [C0]
    for i in range(7):
        rec.append(rec[-1].dt() + rec[-1].replace(Ms))
    assert all(rec[i].entry(j) == rows[i].entry(j) for i in range(8) for j in range(1, 9)), \
        "copied closed system does not reproduce full_rows"
    rjets = [[theta_jet(rec[i], j, 7 - i) for j in range(1, 9)] for i in range(8)]
    mjets = [[theta_jet(Ms[l], j, 6) for j in range(1, 9)] for l in range(8)]

    def lcm_den(polys):
        den = 1
        for p in polys:
            for c in p:
                den = math.lcm(den, int(c.q))
        return den

    def scaled(p, s):
        out = []
        for c in p:
            v = c * s
            assert v.q == 1
            out.append(int(v.p))
        while out and out[-1] == 0:
            out.pop()
        return out
    scales = [lcm_den([p for e in rjets[i] for p in e]) for i in range(8)]
    delta = lcm_den([p for row in mjets for e in row for p in e])
    rint = [[[scaled(p, scales[i]) for p in e] for e in rjets[i]] for i in range(8)]
    mint = [[[scaled(p, delta) for p in e] for e in row] for row in mjets]
    from flint import fmpz_poly as ZP
    for i in range(7):
        for j in range(8):
            for k in range(7 - i):
                rhs = delta * (k + 1) * ZP(rint[i][j][k + 1])
                for l_ in range(8):
                    for a_ in range(k + 1):
                        rhs += ZP(rint[i][l_][a_]) * ZP(mint[l_][j][k - a_])
                assert scales[i] * delta * ZP(rint[i + 1][j][k]) == scales[i + 1] * rhs, (i, j, k)
    for i in range(8):
        for j in range(8):
            assert scales[i] * ZP(rows_int[i][j]) == dens[i] * ZP(rint[i][j][0])
    jet_ints = [z for r in rint for e in r for p in e for z in p] + [z for r in mint for e in r for p in e for z in p]
    print("theta jets: scales (bits)", [s.bit_length() for s in scales], "delta bits", delta.bit_length(),
          "integers", len(jet_ints), "max bits", max(abs(z).bit_length() for z in jet_ints),
          "nonzero M entries", sum(1 for row in mint for e in row if any(e)))
    # Truncated route: row and column weights with deg C_i[j] <= RW[i] + CW[j], sum 21 (an optimal dual of the
    # tropical determinant of the entry degrees, swarm/M197/gen/tropical.py); the weighted leading integer
    # matrix and its minor table. Its determinant is the D^21 coefficient of det(rows_int).
    for i in range(8):
        for j in range(8):
            assert len(rows_int[i][j]) <= RW[i] + CW[j] + 1, (i, j)
    assert sum(RW) + sum(CW) == 21
    lead_int = [[rows_int[i][j][RW[i] + CW[j]] if RW[i] + CW[j] < len(rows_int[i][j]) else 0 for j in range(8)]
                for i in range(8)]
    lead_levels = minor_levels([[[v] if v else [] for v in r] for r in lead_int])
    assert poly_ints(lead_levels[7][tuple(range(8))]) == [det_int[21]], "leading determinant is not a_21"
    print("truncated route: leading matrix nonzero entries", sum(1 for r in lead_int for v in r if v),
          "det = D^21 coefficient of the integer determinant")
    levels = minor_levels(rows_int)
    assert poly_ints(levels[7][tuple(range(8))]) == det_int, "minor table disagrees"
    table_ints = [z for lev in levels for v in lev.values() for z in poly_ints(v)]
    print("minor table: entries per level", [len(lev) for lev in levels], "integers", len(table_ints),
          "max bits", max(abs(z).bit_length() for z in table_ints))
    print("row denominators (bits)", [d.bit_length() for d in dens], "product bits", prod_den.bit_length())
    # Rigid motions: D^2 (D^2+1)^2 divides.
    from flint import fmpq_poly
    q, rem = divmod(det_q, fmpq_poly([0, 0, 1, 0, 2, 0, 1]))
    assert rem == 0
    quot_int = ints_of(q, prod_den)
    # Factored side, from X155's `predicted` (re-derived here with the same formulas).
    T = lambda f: f.dt() / a
    c = -l
    B = -1 / (rho * rho)
    Ip = l / rho
    L = A / b
    omega = A * Ip
    k = -a.dx() / (a * l)
    t = T(rho) / rho
    q_ = T(l) / l
    g = T(b) / b
    eta = L * omega
    St = q_ - t + eta * q_ / (1 + eta)
    m = omega.dx() - l * k * omega
    f = c * (1 + eta)
    beta = k - eta * (rho.dx() / (rho * l))
    chi = (eta * t - g) / b
    J0 = beta * f / c
    vals = {"beta": beta.at0(), "achi": (A * chi).at0(), "B": B.at0(), "J": J0.at0(), "f": f.at0(),
            "S": St.at0(), "m": m.at0(), "a": a.at0()}
    from flint import fmpq_mat
    Mf = fmpq_mat([[0, vals["beta"], vals["achi"], 0], [0, 0, 0, 1], [vals["B"], 0, 0, 0],
                   [0, vals["achi"] * vals["B"], vals["J"], 0]])
    ld = -4 * (vals["f"] * vals["B"] * vals["S"] * vals["beta"] + vals["m"] * vals["achi"] * vals["B"])
    lu = -4 * (vals["f"] * vals["B"] * vals["S"] * vals["achi"] + vals["m"] * vals["J"])
    Lrow = fmpq_mat([[0, ld, lu, 0]])
    fast = fmpq_mat([(Lrow * Mf**i).tolist()[0] for i in (3, 4, 5, 6)]).det()
    # Slow rows exactly as in X155 `predicted`.
    Delta = beta * J0 - A * A * chi * chi * B
    H = chi / c
    ds = A * A * chi * H / Delta
    us = -A * beta * H / Delta
    p = 2 * eta * t
    Cd = c * B * (p - 2 * (q_ - t))
    Vu = B * (L.dx() + l * k * L) - 2 * omega * (rho.dx() / (rho * l)) * f - m
    aa = p + Cd * ds + Vu * us
    bb = A * (Vu * c * B * ds + Cd * f * us + Vu - m)
    row = [J0, H, cd.J(0), cd.J(0)]
    slow_rows = []
    for _ in range(4):
        slow_rows.append([z.at0() for z in row])
        q0, q1, q2, q3 = row
        row = [T(q0) + aa * q0 + bb * q1, T(q1) + p * q1, T(q2) + Ip * q0 - A * m * q3, T(q3) + Ip * q1]
    slow = fmpq_mat(slow_rows).det()
    assert vals["a"] ** 43 * fast * slow == lead, "re-derived factors differ from X155's predicted"
    closed = -256 * vals["B"] ** 6 * (vals["beta"] * vals["J"] - vals["achi"] ** 2 * vals["B"]) ** 5 * \
        (vals["beta"] * vals["B"] * vals["f"] ** 2 * vals["S"] ** 2 - vals["J"] * vals["m"] ** 2) ** 2
    assert closed == fast, "M191 closed form differs"
    print("a^43 fast slow = top coefficient:", lead == det_q[21], "fast", fast, "slow", slow)
    print("jet values", {k_: str(v) for k_, v in vals.items()})
    allints = [z for r in rows_int for p in r for z in p] + det_int + dens + quot_int + table_ints + jet_ints + \
        scales + [delta]
    print("lint64 (literals, >=2^64, worst low-64 collision, max 2-adic valuation, max bits)", lint64(allints))
    digest = hashlib.sha256()
    for z in det_int:
        digest.update(f"{z},".encode())
    print("sha256 of integer determinant coefficients", digest.hexdigest())
    if not args.emit:
        return
    srcs = f"swarm/X155/check_det.py {sha(SRC)}\nlean-pressure/gen/angular_eight.py {sha(ME)}"
    regen = f"swarm/sw run M197 lean-pressure/gen/angular_eight.py --case \"{args.case}\" --emit"
    out = []
    out.append("module\n\npublic import Mathlib.Data.Rat.Init\npublic import Mathlib.Algebra.Order.Field.Rat\n"
               "public import Mathlib.LinearAlgebra.Matrix.Notation\n")
    out.append(f"/-! The eight constraint rows of X155 (16) at one jet, case `{case}` of "
               "`swarm/X155/check_det.py`,\nat flux `x = 0` and meridian `θ = 0`, in that script's coordinate "
               "convention (`∂_θ`, columns `y d u e s w h r`).\nRow `i` is `rowNum i / rowDen i`; each entry "
               "is a coefficient list in `D` (low to high). Also the jet values\nof X155 (17)-(18) and the slow "
               f"4 × 4 matrix of §4, for the factored side.\nGenerated by `lean-pressure/gen/angular_eight.py`; "
               f"do not edit. Regenerate from the repository root:\n`{regen}`.\n"
               f"Taylor caps x, θ (inclusive): {cd.XCAP}, {cd.ctx.cap - 1}. Source SHA-256:\n{srcs} -/\n")
    out.append("@[expose] public section\n\nnamespace QS.AngularEight\n\nnoncomputable section\n")
    out.append("/-- The common denominator `d_i` of row `i`. -/")
    out.append("def rowDen : List ℕ :=\n  [" + ", ".join(f"nat_lit {d}" for d in dens) + "]\n")
    out.append("/-- `d_i` times row `C_i`: eight entries, each an integer coefficient list in `D`. -/")
    body = ",\n".join("   [" + ",\n    ".join(lean_intlist(p) for p in r) + "]" for r in rows_int)
    out.append("def rowNum : List (List (List ℤ)) :=\n  [" + body.lstrip() + "]\n")
    out.append("/-- The determinant of the integer matrix `rowNum` (X155's elimination; sympy Berkowitz agrees). -/")
    out.append("def detNum : List ℤ :=\n  " + lean_intlist(det_int) + "\n")
    out.append("/-- `detNum / (D^2 (D^2+1)^2)`, the rigid-motion quotient. -/")
    out.append("def detQuot : List ℤ :=\n  " + lean_intlist(quot_int) + "\n")
    out.append("end\n")
    names = {"a": "jetScale", "beta": "jetBeta", "achi": "jetAChi", "B": "jetB", "J": "jetJ", "f": "jetF",
             "S": "jetS", "m": "jetM"}
    docs = {"a": "the angular scale factor `a` (`T = a⁻¹ ∂_θ`)", "beta": "`β = k - η z`",
            "achi": "`A χ`", "B": "`B_0 = -ρ⁻²`", "J": "`J = β f / c`", "f": "`f = c (1 + η)`",
            "S": "`Ŝ = S + η q / (1 + η)`", "m": "`m = X ω - ℓ k ω`"}
    for key in ["a", "beta", "achi", "B", "J", "f", "S", "m"]:
        out.append(f"/-- The jet value of {docs[key]} at the point. -/")
        out.append(f"def {names[key]} : ℚ := {lean_rat(vals[key])}\n")
    out.append("/-- The slow rows of X155 §4 (`C_s = (J, H, 0, 0)` and three `T C + C M_s` steps) at the point. -/")
    mat = ";\n    ".join(", ".join(lean_rat(z) for z in r) for r in slow_rows)
    out.append("def slowMatrix : Matrix (Fin 4) (Fin 4) ℚ :=\n  !![" + mat + "]\n")
    out.append(f"/-- The value `a^43 · fast · slow` predicted by X155 and recomputed by the generator. -/")
    out.append(f"def predictedTop : ℚ := {lean_rat(lead)}\n")
    out.append("end QS.AngularEight\n")
    text = "\n".join(out)
    OUT.write_text(text)
    print(f"wrote {OUT.relative_to(ROOT)} {len(text.encode())} bytes sha256 {hashlib.sha256(text.encode()).hexdigest()}")
    # The memo table of trailing minors (certificate for `QS.AngularEight.tableOk`).
    out = []
    out.append("module\n\npublic import Mathlib.Data.Int.Init\n")
    out.append("/-! Minors of the last `k` rows of `rowNum` (`QS/Data/AngularEightData.lean`) on every sorted "
               "column list,\nlevels `k = 1, …, 8`; each entry is (columns, coefficient list in `D`). A witness "
               "for `QS.AngularEight.tableOkH`\n(and `tableOk`), which re-derives every entry by one Laplace step "
               "from the previous level; it is not\ntrusted, nor are the position hints `minorHints`.\nGenerated by `lean-pressure/gen/angular_eight.py`; do not "
               f"edit. Regenerate from the repository root:\n`{regen}`. Source SHA-256:\n{srcs} -/\n")
    out.append("@[expose] public section\n\nnamespace QS.AngularEight\n\nnoncomputable section\n")
    for k, lev in enumerate(levels, 1):
        ents = ",\n   ".join("([" + ", ".join(f"nat_lit {c}" for c in cs) + "], " + lean_intlist(poly_ints(v)) + ")"
                           for cs, v in lev.items())
        out.append(f"/-- Level {k}: minors of rows {8 - k}..7. -/")
        out.append(f"def minorLevel{k} : List (List ℕ × List ℤ) :=\n  [{ents}]\n")
    out.append("/-- The eight levels. -/")
    out.append("def minorTable : List (List (List ℕ × List ℤ)) :=\n  [" +
               ", ".join(f"minorLevel{k}" for k in range(1, 9)) + "]\n")
    out.append(lean_hints(level_hints(levels), "minorHints", "`minorTable`"))
    out.append("end\n\nend QS.AngularEight\n")
    text = "\n".join(out)
    OUT2.write_text(text)
    print(f"wrote {OUT2.relative_to(ROOT)} {len(text.encode())} bytes sha256 {hashlib.sha256(text.encode()).hexdigest()}")
    # The closed-system input and the certificate rows of the meridional recursion.
    out = []
    out.append("module\n\npublic import Mathlib.Data.Int.Init\n")
    out.append("/-! The input of X155 (16) at flux `x = 0`, case as in `QS/Data/AngularEightData.lean`: the "
               "θ-jets of the\nfirst constraint row `C_0` (orders `0..7`) and of the matrix `M` of "
               "`∂_θ (y,d,u,e,s,w,h,r)` (orders `0..6`),\nfrom X155's `full_rows` (copied verbatim in the "
               "generator, which checks that the recursion reproduces\n`full_rows`). Entry `[l][j][k]` of "
               "`jetMNum` is `jetDelta` times the coefficient of `θ^k` in `M l j`;\n`rowJets[i][j][k]` is "
               "`rowScale i` times the coefficient of `θ^k` in `C_i j` (`k ≤ 7 - i`). Rows `i ≥ 1`\nare a "
               "witness: `QS.AngularEight.jetChainOk` re-derives them from row 0 and `M`.\nGenerated by "
               "`lean-pressure/gen/angular_eight.py`; do not edit. Regenerate from the repository root:\n"
               f"`{regen}`. Source SHA-256:\n{srcs} -/\n")
    out.append("@[expose] public section\n\nnamespace QS.AngularEight\n\nnoncomputable section\n")
    out.append("/-- The common denominator `δ` of the θ-jets of `M`. -/")
    out.append(f"def jetDelta : ℤ := {lean_int(delta)}\n")
    out.append("/-- The scale `s_i` of the jets of row `i`. -/")
    out.append("def rowScale : List ℤ :=\n  [" + ", ".join(lean_int(s) for s in scales) + "]\n")
    for l_ in range(8):
        body = ",\n   ".join("[" + ", ".join(lean_intlist(p) for p in e) + "]" for e in mint[l_])
        out.append(f"/-- Row {l_} of `δ M` (the θ-derivative of variable {l_}), θ-orders `0..6`. -/")
        out.append(f"def jetMRow{l_} : List (List (List ℤ)) :=\n  [{body}]\n")
    out.append("/-- `δ M`: rows, entries, θ-orders. -/")
    out.append("def jetMNum : List (List (List (List ℤ))) :=\n  [" +
               ", ".join(f"jetMRow{l_}" for l_ in range(8)) + "]\n")
    for i in range(8):
        body = ",\n   ".join("[" + ", ".join(lean_intlist(p) for p in e) + "]" for e in rint[i])
        out.append(f"/-- `s_{i} C_{i}`: entries, θ-orders `0..{7 - i}`. -/")
        out.append(f"def rowJet{i} : List (List (List ℤ)) :=\n  [{body}]\n")
    out.append("/-- The rows `s_i C_i` as θ-jets. -/")
    out.append("def rowJets : List (List (List (List ℤ))) :=\n  [" +
               ", ".join(f"rowJet{i}" for i in range(8)) + "]\n")
    out.append("end\n\nend QS.AngularEight\n")
    text = "\n".join(out)
    OUT3.write_text(text)
    print(f"wrote {OUT3.relative_to(ROOT)} {len(text.encode())} bytes sha256 {hashlib.sha256(text.encode()).hexdigest()}")
    # The minor table of the weighted leading matrix (certificate for the truncated route).
    out = []
    out.append("module\n\npublic import Mathlib.Data.Int.Init\n")
    out.append("/-! Minors of the last `k` rows of the weighted leading integer matrix "
               f"`rowNum i j [r_i + c_j]`,\nweights `r = {RW}`, `c = {CW}` (sum 21), levels `k = 1, …, 8`; "
               "a witness for `QS.AngularEight.tableOkH`\nin `QS/Lib/AngularEightTruncated.lean` (with the untrusted "
               "position hints `leadHints`). Generated by "
               "`lean-pressure/gen/angular_eight.py`; do not edit.\nRegenerate from the repository root:\n"
               f"`{regen}`. Source SHA-256:\n{srcs} -/\n")
    out.append("@[expose] public section\n\nnamespace QS.AngularEight\n\nnoncomputable section\n")
    for k, lev in enumerate(lead_levels, 1):
        ents = ",\n   ".join("([" + ", ".join(f"nat_lit {c}" for c in cs) + "], " + lean_intlist(poly_ints(v)) + ")"
                           for cs, v in lev.items())
        out.append(f"/-- Level {k} of the leading table. -/")
        out.append(f"def leadLevel{k} : List (List ℕ × List ℤ) :=\n  [{ents}]\n")
    out.append("/-- The eight levels of the leading table. -/")
    out.append("def leadTable : List (List (List ℕ × List ℤ)) :=\n  [" +
               ", ".join(f"leadLevel{k}" for k in range(1, 9)) + "]\n")
    out.append(lean_hints(level_hints(lead_levels), "leadHints", "`leadTable`"))
    out.append("end\n\nend QS.AngularEight\n")
    text = "\n".join(out)
    OUT4.write_text(text)
    print(f"wrote {OUT4.relative_to(ROOT)} {len(text.encode())} bytes sha256 {hashlib.sha256(text.encode()).hexdigest()}")


if __name__ == "__main__":
    main()
