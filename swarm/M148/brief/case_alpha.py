"""M148 brief writer, first test, part 1: a threefold over a position surface on which c is algebraic over C(t).

Setting (chart, field and rows of the brief). Let S be an irreducible D-invariant threefold whose position image B is
a surface on which c = gamma(t) is algebraic over C(t) (one of the surface types that the velocity boundary alone
does not exclude, see BRIEF_NOTES.md). Write y = Dt/t = 2(c + d - a) - dl t and g1 = t gamma'/gamma, g2 = t g1', ...
(algebraic over C(t)), so D gamma = gamma g1 y, D g_j = g_{j+1} y. On S:
  Dc = c (u + sigma)        =>  u = U := g1 y - sigma,
  Du = A + e - u^2          =>  e = Eta := D(U) + U^2 - A          (D(U) needs no Dv),
  Dv = A - e - v^2          (defines D on v),
  De = D_e                  =>  W := D(Eta) - D_e|  vanishes on S,
  R0 = Xi_4 - hFFF          =>  Xi_4| constant on S, so (D Xi_4)| vanishes on S modulo W.
So S is a hypersurface in the 4-space (t, d, a, v) (over the jets), contained in V(W, (D Xi_4)|). Necessary: W and
(D Xi_4)| have a common factor in (a, v) at the generic point of B, hence at random (t, d, jets). This script computes
the gcd in Q[a, v] at random rational constants, positions and jets; and, with --jets, the resultant in v as a
polynomial in a with symbolic jets (g1, g2, g3, g4, gm = gamma) at random t, d and constants.

Usage: case_alpha.py [--dl0] [--jets] [--seed N]
  --dl0: delta = 0 (control: is delta needed?)
"""
import random
import sys
import time
from collections import defaultdict
from fractions import Fraction

from flint import fmpq, fmpq_mpoly_ctx

from common import CH, Dchart, FIELD, xi4

T0 = time.time()
args = sys.argv[1:]
DL0 = "--dl0" in args
JETS = "--jets" in args
SEED = int(args[args.index("--seed") + 1]) if "--seed" in args else 1
rng = random.Random(SEED)


def rq():
    return Fraction(rng.choice([-1, 1]) * rng.randint(1, 30), rng.randint(1, 13))


CONSTV = {n: rq() for n in ("dl", "hF", "hFF", "omF", "omG", "lFF", "lFG", "lGG")}
CONSTV.update({n: Fraction(0) for n in ("hFFF", "hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")})
if DL0:
    CONSTV["dl"] = Fraction(0)
print("constants", {k: str(v) for k, v in CONSTV.items() if v}, flush=True)

TN = ("t", "ti", "d", "di", "a", "v", "gm", "gmi", "g1", "g2", "g3", "g4")
RT = fmpq_mpoly_ctx.get(TN)
IX = {n: i for i, n in enumerate(TN)}
G = dict(zip(TN, RT.gens()))


def K(x):
    return RT.constant(fmpq(x.numerator, x.denominator))


def norm(f):
    out = defaultdict(fmpq)
    pairs = ((IX["t"], IX["ti"]), (IX["d"], IX["di"]), (IX["gm"], IX["gmi"]))
    for ex, co in zip(f.monoms(), f.coeffs()):
        ex = list(ex)
        for i, j in pairs:
            m = min(ex[i], ex[j])
            ex[i] -= m
            ex[j] -= m
        out[tuple(ex)] += co
    return RT.from_dict({k: v for k, v in out.items() if v})


t, ti, d, di, a, v, gm, gmi, g1, g2, g3, g4 = (G[n] for n in TN)
dl, hF = K(CONSTV["dl"]), K(CONSTV["hF"])
y = 2 * (gm + d - a) - dl * t
sigma = dl * t + 2 * (gm - d)
der = {
    "t": t * y, "ti": -ti * y, "d": d * (v - sigma), "di": -di * (v - sigma), "a": hF - a * a - 2 * dl * t * gm,
    "gm": gm * g1 * y, "gmi": -gmi * g1 * y, "g1": g2 * y, "g2": g3 * y, "g3": g4 * y,
}
der = {k: norm(w) for k, w in der.items()}


def D(f):
    out = RT.constant(0)
    for n, w in der.items():
        df = f.derivative(IX[n])
        if not df.is_zero():
            out += df * w
    return norm(out)


def sub(f, U, E):
    s = {"t": t, "ti": ti, "c": gm, "ci": gmi, "d": d, "di": di, "a": a, "u": U, "v": v, "e": E}
    for n in CH:
        if n not in s:
            s[n] = K(CONSTV[n])
    return norm(f.compose(*[s[n] for n in CH], ctx=RT))


U = norm(g1 * y - sigma)
assert U.degrees()[IX["v"]] == 0
A = sub(FIELD["A"], U, RT.constant(0))
Eta = norm(D(U) + U * U - A)
der["v"] = norm(A - Eta - v * v)
W = norm(D(Eta) - sub(FIELD["D_e"], U, Eta))
print(f"U {len(U)}, Eta {len(Eta)}, W {len(W)} terms  {time.time()-T0:.1f}s", flush=True)
DX = Dchart(xi4())
print(f"D Xi_4 on the chart: {len(DX)} terms  {time.time()-T0:.1f}s", flush=True)

# random positions and jets (t, d, gamma, g1..g4); bivariate in (a, v)
RB = fmpq_mpoly_ctx.get(("a", "v"))
aB, vB = RB.gens()


def to_biv(f, vals):
    s = [RB.constant(fmpq(vals[n].numerator, vals[n].denominator)) if n in vals else None for n in TN]
    s[IX["a"]], s[IX["v"]] = aB, vB
    return f.compose(*s, ctx=RB)


def chart_biv(f, vals):
    """Substitute into a chart polynomial: positions numeric, u = U, e = Eta (bivariate)."""
    Ub, Eb = to_biv(U, vals), to_biv(Eta, vals)
    s = {"t": vals["t"], "ti": 1 / vals["t"], "c": vals["gm"], "ci": 1 / vals["gm"], "d": vals["d"],
         "di": 1 / vals["d"]}
    args_ = []
    for n in CH:
        if n in s:
            args_.append(RB.constant(fmpq(s[n].numerator, s[n].denominator)))
        elif n == "a":
            args_.append(aB)
        elif n == "u":
            args_.append(Ub)
        elif n == "v":
            args_.append(vB)
        elif n == "e":
            args_.append(Eb)
        else:
            x = CONSTV[n]
            args_.append(RB.constant(fmpq(x.numerator, x.denominator)))
    return f.compose(*args_, ctx=RB)


X4 = xi4()
for trial in range(3):
    vals = {n: rq() for n in ("t", "d", "gm", "g1", "g2", "g3", "g4")}
    if "--half" in args:   # the special surface c = C t^(-1/2): g1 = -1/2, g2 = g3 = g4 = 0
        vals.update(g1=Fraction(-1, 2), g2=Fraction(0), g3=Fraction(0), g4=Fraction(0))
    if "--const" in args:  # c constant: g1 = g2 = g3 = g4 = 0
        vals.update(g1=Fraction(0), g2=Fraction(0), g3=Fraction(0), g4=Fraction(0))
    vals["ti"], vals["di"], vals["gmi"] = 1 / vals["t"], 1 / vals["d"], 1 / vals["gm"]
    Wb = to_biv(W, vals)
    DXb = chart_biv(DX, vals)
    Xb = chart_biv(X4, vals)
    gd = Wb.gcd(DXb)
    print(f"trial {trial}: deg W (a,v) = {Wb.degrees()}, deg D Xi4| = {DXb.degrees()}, deg Xi4| = {Xb.degrees()}, "
          f"gcd(W, D Xi4|) = {gd}  {time.time()-T0:.1f}s", flush=True)
    if "--half" in args or "--const" in args:
        print("   W factors:", Wb.factor(), flush=True)
        print("   gcd(W, Xi4| - const) via resultant in v, deg in a:",
              Wb.resultant(DXb, "v").degrees(), flush=True)

if JETS:
    # symbolic jets gm, g1..g4 at random t, d: resultant in v of W and D Xi4|, coefficients in a, then the ideal in
    # Q[gm, g1, g2, g3, g4] (Singular, saturated by gm); unit ideal => no S of this type at generic t.
    import subprocess
    JN = ("a", "v", "gm", "gmi", "g1", "g2", "g3", "g4")
    RJ = fmpq_mpoly_ctx.get(JN)
    gj = dict(zip(JN, RJ.gens()))
    vals = {n: rq() for n in ("t", "d")}
    vals["ti"], vals["di"] = 1 / vals["t"], 1 / vals["d"]

    def to_j(f):
        s = []
        for n in TN:
            if n in vals:
                s.append(RJ.constant(fmpq(vals[n].numerator, vals[n].denominator)))
            else:
                s.append(gj[n])
        return f.compose(*s, ctx=RJ)

    Uj, Ej = to_j(U), to_j(Eta)
    Wj = to_j(W)
    s = []
    for n in CH:
        if n in ("t", "ti", "d", "di"):
            x = vals[n]
            s.append(RJ.constant(fmpq(x.numerator, x.denominator)))
        elif n == "c":
            s.append(gj["gm"])
        elif n == "ci":
            s.append(gj["gmi"])
        elif n in ("a", "v"):
            s.append(gj[n])
        elif n == "u":
            s.append(Uj)
        elif n == "e":
            s.append(Ej)
        else:
            x = CONSTV[n]
            s.append(RJ.constant(fmpq(x.numerator, x.denominator)))
    DXj = DX.compose(*s, ctx=RJ)

    def clear_gmi(f):
        k = f.degrees()[JN.index("gmi")]
        out = defaultdict(fmpq)
        ig, igi = JN.index("gm"), JN.index("gmi")
        for ex, co in zip(f.monoms(), f.coeffs()):
            ex = list(ex)
            ex[ig] += k - ex[igi]
            ex[igi] = 0
            out[tuple(ex)] += co
        return RJ.from_dict({kk: vv for kk, vv in out.items() if vv})

    Wj, DXj = clear_gmi(Wj), clear_gmi(DXj)
    print(f"jets symbolic at t={vals['t']}, d={vals['d']}: W {len(Wj)} terms, D Xi4| {len(DXj)} terms  "
          f"{time.time()-T0:.1f}s", flush=True)
    res = Wj.resultant(DXj, "v")
    print(f"resultant in v: {len(res)} terms, deg {res.degrees()}  {time.time()-T0:.1f}s", flush=True)
    ia = JN.index("a")
    coeffs = defaultdict(lambda: RJ.constant(0))
    for ex, co in zip(res.monoms(), res.coeffs()):
        e2 = list(ex)
        k = e2[ia]
        e2[ia] = 0
        coeffs[k] += RJ.from_dict({tuple(e2): co})
    gens = [str(c).replace("**", "^") for c in coeffs.values() if not c.is_zero()]
    print(f"{len(gens)} coefficient polynomials in the jets", flush=True)
    for k in sorted(coeffs, reverse=True)[:3]:
        c = coeffs[k]
        fac = c.factor()
        print(f"  [a^{k}] {len(c)} terms; factors: const {fac[0]}, "
              + "; ".join(f"({len(f)} terms, deg {f.degrees()})^{m}" if len(f) > 6 else f"({f})^{m}"
                          for f, m in fac[1]), flush=True)
    CHAR = 32003   # modular std (a first test; CLAIM level)
    script = (f"ring r = {CHAR}, (gm, g1, g2, g3, g4), dp;\noption(redSB);\nideal I = " + ",\n".join(gens) + ";\n"
              'LIB "elim.lib";\ndef L = sat(I, gm);\nideal J; if (typeof(L) == "list") { J = L[1]; } else { J = L; }\n'
              'ideal S = std(J);\n"dim", dim(S); "size", size(S);\nif (size(S) <= 8) { S; }\n"END";\nquit;\n')
    tag = ("dl0" if DL0 else "dl") + f"_s{SEED}"
    (OUT := __import__("pathlib").Path(__file__).parent / f"case_alpha_jets_{tag}.sing").write_text(script)
    p = subprocess.run(["Singular", "-q"], input=script, text=True, capture_output=True, timeout=1800)
    if p.returncode or "END" not in p.stdout or "error" in (p.stdout + p.stderr).lower():
        print("SINGULAR FAILED", p.stdout[-1500:], p.stderr[-1500:])
        sys.exit(3)
    print(p.stdout.strip(), flush=True)
print(f"done {time.time()-T0:.1f}s")
