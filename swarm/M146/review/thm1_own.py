"""M146 referee: independent re-derivation of Theorem 1, Step 3 (result.md Sec. 3).

The field (A and D eta) is taken from the X88 referee's own engine swarm/X88/review/own.py (mirror section Kb = 1,
own solution of C3 and W11 from the raw rows; no M146 file, no field.txt). Own algebra in sympy.
Family 1: d = d0, c = c0 + kap/t, omF = 4 + 24 d0 kap.  Family 2: the mirror (c = c0, d = d0 + kap/t).
On the surface (t, a) are coordinates; u, v, eta are forced by (E2), (E3) and one of (E5)/(E6); the remaining
two components of (1) must hold identically in (t, a). Their numerators' coefficients in (t, a) are written to
thm1_ideal_<fam>.txt (Singular syntax) for the ideal decision (thm1_decide.py).
Usage: SW_CORES=4-13 swarm/sw run M146 swarm/M146/review/thm1_own.py
"""
import sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
import own  # noqa: E402
import sympy as sp  # noqa: E402

t0 = time.time()
fld = own.Field({p: None for p in own.PROF}, None)
S = {n: sp.Symbol(n) for n in own.NAMES}


def to_sp(f):
    out = 0
    for ex, co in zip(f.monoms(), f.coeffs()):
        term = sp.Rational(int(co.p), int(co.q))
        for n, e in zip(own.NAMES, ex):
            if e:
                term *= S[n] ** e
        out += term
    return out


A = to_sp(fld.A)
De = to_sp(fld.base_field["e"])
assert not (A.has(S["e"])), "A contains eta"
print("field from own.py: A %d terms, De %d terms (%.1fs)" % (len(sp.Add.make_args(A)), len(sp.Add.make_args(De)),
      time.time() - t0), flush=True)
t, a, c0, d0, kap = sp.symbols("t a c0 d0 kap")
dl, hF = S["dl"], S["hF"]
consts_used = set()


def subs_all(expr, cS, dS, uS, vS, eS, omFS):
    rep = {S["t"]: t, S["ti"]: 1 / t, S["c"]: cS, S["ci"]: 1 / cS, S["d"]: dS, S["di"]: 1 / dS,
           S["a"]: a, S["u"]: uS, S["v"]: vS, S["e"]: eS, S["omF"]: omFS}
    return expr.xreplace(rep)


def family(which):
    if which == 1:
        cS, dS = c0 + kap / t, d0
        omFS = 4 + 24 * d0 * kap
    else:
        cS, dS = c0, d0 + kap / t
        omFS = 4 + 24 * c0 * kap
    Dt = t * (2 * (cS + dS - a) - dl * t)
    Da = hF - a ** 2 - 2 * dl * t * cS

    def DS(g):
        return sp.diff(g, t) * Dt + sp.diff(g, a) * Da
    sig = dl * t + 2 * (cS - dS)
    Dc, Dd = DS(cS), DS(dS)
    uS = Dc / cS - sig          # (E2)
    vS = Dd / dS + sig          # (E3)
    AS = subs_all(A, cS, dS, uS, vS, 0, omFS)
    if which == 1:              # v = sigma: (E6) gives eta
        eS = AS - vS ** 2 - DS(vS)
        C1 = DS(uS) - (AS + eS - uS ** 2)          # (E5)
    else:                       # u = -sigma: (E5) gives eta
        eS = DS(uS) - AS + uS ** 2
        C1 = DS(vS) - (AS - eS - vS ** 2)          # (E6)
    C2 = DS(eS) - subs_all(De, cS, dS, uS, vS, eS, omFS)   # (E7)
    gens = []
    for C in (C1, C2):
        num, den = sp.fraction(sp.cancel(sp.together(C)))
        print("family %d: denominator %s" % (which, sp.factor(den)), flush=True)
        P = sp.Poly(sp.expand(num), t, a)
        gens += [co for co in P.coeffs()]
    return gens


for fam in (1, 2):
    g = family(fam)
    syms = sorted(set().union(*[x.free_symbols for x in g]), key=str)
    print("family %d: %d coefficient polynomials in %s (%.1fs)" % (fam, len(g), [str(s) for s in syms],
          time.time() - t0), flush=True)
    txt = ",\n".join(str(sp.expand(x)).replace("**", "^") for x in g)
    (HERE / ("thm1_ideal_%d.txt" % fam)).write_text("ideal I = " + txt + ";\n")
# ---- the decision, by hand-readable steps (family 1; family 2 is the mirror c0 <-> d0) ----
# On U: d0 != 0 (family 1) resp. c0 != 0 (family 2), and (c0, kap) resp. (d0, kap) not both 0.
oms, hFF, omG = S["omG"], S["hFF"], S["omG"]
def check_chain(fam, gens):
    x0, y0 = (c0, d0) if fam == 1 else (d0, c0)     # x0: the constant part of the moving coordinate, y0 the fixed one
    G = [sp.expand(g) for g in gens]
    def present(p):
        p = sp.expand(p)
        return any(sp.simplify(g / p).is_Rational for g in G if g != 0)
    s1 = present(kap * (16 * y0 * kap + 1)); s2 = present(y0 * kap * (208 * y0 * kap - 5))
    print("family %d, step 1: kap*(16*%s*kap+1) and %s*kap*(208*%s*kap-5) are (multiples of) coefficients: %s %s"
          % (fam, y0, y0, y0, s1, s2))
    print("   so kap = 0 (else 16*%s*kap = -1 and 208*%s*kap = 5, but 208 = 13*16 and -13 != 5)" % (y0, y0))
    s3 = present(x0 * y0 ** 2 * dl)
    print("family %d, step 2: %s*%s^2*dl is (a multiple of) a coefficient: %s; at kap = 0, %s != 0 (c, d != 0), so dl = 0"
          % (fam, x0, y0, s3, x0))
    G0 = [sp.factor(g.subs({kap: 0, dl: 0})) for g in G]
    s4 = any(sp.simplify(g / (x0 * y0 * (c0 + d0))).is_Rational for g in G0 if g != 0)
    s5 = any(sp.simplify(g / (x0 ** 2 * y0 * (17 * x0 - 3 * y0))).is_Rational for g in G0 if g != 0) or \
         any(sp.simplify(g / (x0 * y0 ** 2 * (17 * x0 - 3 * y0))).is_Rational for g in G0 if g != 0)
    print("family %d, step 3: at kap = dl = 0, multiples of %s and of (17*%s-3*%s) times a monomial in c0, d0 occur: %s %s"
          % (fam, x0 * y0 * (c0 + d0), x0, y0, s4, s5))
    print("   so c0 = -d0 and 17*%s = 3*%s, hence 20*%s = 0: contradiction with c0*d0 != 0" % (x0, y0, y0))
    return s1 and s2 and s3 and s4 and s5
ok = True
for fam in (1, 2):
    txt = (HERE / ("thm1_ideal_%d.txt" % fam)).read_text()
    gens = [sp.sympify(s) for s in txt[txt.index("=") + 1:txt.rindex(";")].replace("^", "**").split(",\n")]
    ok = check_chain(fam, gens) and ok
print("THEOREM 1 STEP 3 RE-DERIVED (no constant value, no hypothesis on dl or hF):", ok)
print("done %.1fs" % (time.time() - t0))
