"""M160 referee: Lemma H'' on the rows of a second exporter (X88 raw.py via swarm/X89/review/indep_rows.py).

The lane checks its identities on M148's chart rows (= X88's files, Singular). Here: the X89-numbered rows of the
X88 lane engine (rows 3j = output j at order 0; row 4 = charged derivative of W12/i, row 7 = of W21/i), flint, and
eta-division by row 0 (6 H03) in the Laurent ring of t, c, d. Checks
  (0) the h_FFFF coefficients of R3..R7 (rows 9, 12, 15, 18, 21) and that rows 0-8 contain no h_FFFF;
  (1) E3 + t^2/24 R1' + t c (t^2/6 R2 + t/4 R1) = 0 mod R0
  (2) E4 + t/6 R1' + 2/3 t^2 c R2 = 0 mod R0
  (3) E6 - 1/6 R2' - 2d/(3t) R1 = 0 mod R0
  (4) E7 - E6/(4t) - d/(4t) R2 = 0 mod R0
with E_j = R_j - c_j R5, c = (t^2/6, 2t/3, -, 2/(3t), 1/(6t^2)); and E_j free of h_FFFF.
Also the leading forms at the type-(a) weights of M148 Prop. 2 (a, s, m, eta) = (1, 1, 2, 3): the weight-10 form of
E3 and of 64 t^2 R5 - 384 R3, as polynomials in m, t, c, d.
"""
import pickle
import sys
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "M160" / "review"))
import indep9  # noqa: E402

PROF = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
OFF = 60
NAMES = ("t", "c", "d", "a", "u", "v", "e", *PROF)
CTX = fmpq_mpoly_ctx.get(NAMES)
IE = NAMES.index("e")
IH4 = NAMES.index("hFFFF")


def poly(row):
    d = {}
    for (T, C, D, a, u, v, e, *pr), (p, q) in row.items():
        d[(T + OFF, C + OFF, D + OFF, a, u, v, e, *pr)] = fmpq(p, q)
    return CTX.from_dict(d)


def mono(t=0, c=0, d=0, coef=1):
    return CTX.from_dict({(t, c, d) + (0,) * (len(NAMES) - 3): fmpq(Fraction(coef).numerator,
                                                                    Fraction(coef).denominator)})


def shift_of(f):
    """minimal exponents of t, c, d (relative to the offset bookkeeping we track separately)"""
    ex = [e for e, _ in f.terms()]
    return tuple(min(x[k] for x in ex) for k in range(3))


def eta_coeffs(f):
    out = defaultdict(dict)
    for ex, c in f.terms():
        k = ex[IE]
        ex2 = list(ex)
        ex2[IE] = 0
        out[k][tuple(ex2)] = c
    return {k: CTX.from_dict(v) for k, v in out.items()}


def reduce_eta(f, R0, base):
    """f, R0 polynomials with t,c,d exponents carried with offsets (f: base offset `base`, R0: OFF).
    Returns the remainder of f modulo R0 in eta (Laurent ring), multiplied by a monomial unit."""
    lc = eta_coeffs(R0)[2]
    assert len(lc) == 1, "eta^2 coefficient of R0 is not a monomial"
    (lex, lco), = lc.terms()
    # make f divisible: multiply f by a large monomial in t, c, d
    f = f * mono(200, 200, 200)
    it = 0
    while True:
        cf = eta_coeffs(f)
        k = max(cf) if cf else -1
        if k < 2:
            return f
        fk = cf[k]
        # divide fk by the monomial lc (exponents in t,c,d only, plus 2*OFF offset bookkeeping)
        q = {}
        for ex, c in fk.terms():
            ex2 = list(ex)
            for j in range(3):
                ex2[j] -= lex[j]
                assert ex2[j] >= 0
            ex2[IE] = k - 2
            q[tuple(ex2)] = c / lco
        q = CTX.from_dict(q)
        f = f - q * R0
        it += 1


def main():
    t0 = time.time()
    R = indep9.get_rows()
    P = {i: poly(R[i]) for i in (0, 3, 4, 6, 7, 9, 12, 15, 18, 21)}
    print(f"rows loaded [{time.time()-t0:.0f}s]", flush=True)
    # (0) h_FFFF
    for i in range(9):
        assert all(k[7 + PROF.index("hFFFF")] == 0 for k in R[i]), i
    print("rows 0-8: no h_FFFF (second exporter)")
    for i in (9, 12, 15, 18, 21):
        terms = [(k, Fraction(*R[i][k])) for k in R[i] if k[7 + PROF.index("hFFFF")]]
        print(f"row {i}: h_FFFF terms: {[(k[:7], k[7:], str(c)) for k, c in terms]}")
    # offsets: P[i] has t,c,d shifted by OFF. Multiplying by t^k means mono(k,0,0); all summands keep the same OFF.
    t2 = mono(2); t1 = mono(1)
    R0, R1, R1p, R2, R2p = P[0], P[3], P[4], P[6], P[7]
    R3, R4, R5, R6, R7 = P[9], P[12], P[15], P[18], P[21]
    # Laurent multipliers 1/t, 1/t^2: multiply the whole identity by t^2 instead
    E3 = R3 - mono(2, 0, 0, Fraction(1, 6)) * R5
    E4 = R4 - mono(1, 0, 0, Fraction(2, 3)) * R5
    E6t = mono(1) * R6 - mono(0, 0, 0, Fraction(2, 3)) * R5          # t * E6
    E7t2 = mono(2) * R7 - mono(0, 0, 0, Fraction(1, 6)) * R5         # t^2 * E7
    for name, f in (("E3", E3), ("E4", E4), ("t E6", E6t), ("t^2 E7", E7t2)):
        print(f"{name}: h_FFFF-free: {f.degrees()[IH4] == 0}")
    ids = {
        "(1) E3 + t^2/24 R1' + t c (t^2/6 R2 + t/4 R1)":
            E3 + mono(2, 0, 0, Fraction(1, 24)) * R1p + mono(1, 1, 0) * (mono(2, 0, 0, Fraction(1, 6)) * R2
                                                                       + mono(1, 0, 0, Fraction(1, 4)) * R1),
        "(2) E4 + t/6 R1' + 2/3 t^2 c R2":
            E4 + mono(1, 0, 0, Fraction(1, 6)) * R1p + mono(2, 1, 0, Fraction(2, 3)) * R2,
        "(3) t*(E6 - 1/6 R2' - 2d/(3t) R1)":
            E6t - mono(1, 0, 0, Fraction(1, 6)) * R2p - mono(0, 0, 1, Fraction(2, 3)) * R1,
        "(4) 4 t^3 (E7 - E6/(4t) - d/(4t) R2)":
            mono(1, 0, 0, 4) * E7t2 - mono(1) * E6t - mono(2, 0, 1) * R2,
    }
    for name, f in ids.items():
        r = reduce_eta(f, R0, OFF)
        print(f"{name} mod R0 (eta-division): remainder terms {len(r)}  [{time.time()-t0:.0f}s]", flush=True)
    # sanity: a wrong coefficient must leave a remainder
    bad = E3 + mono(2, 0, 0, Fraction(1, 23)) * R1p + mono(1, 1, 0) * (mono(2, 0, 0, Fraction(1, 6)) * R2
                                                                      + mono(1, 0, 0, Fraction(1, 4)) * R1)
    print(f"control (1/23 in place of 1/24): remainder terms {len(reduce_eta(bad, R0, OFF))}")
    # type (a) weights: s = u+v, m = u-v; u = (s+m)/2, v = (s-m)/2; weights a1 s1 m2 eta3
    W = {"a": 1, "s": 1, "m": 2, "e": 3}
    def topform(row):
        acc = defaultdict(Fraction)
        best = None
        out = defaultdict(Fraction)
        # expand u^i v^j in s, m: keep only the m^(i+j) part... do it properly with sympy-free binomials
        from math import comb
        for (T, C, D, a, u, v, e, *pr), (p, q) in row.items():
            c0 = Fraction(p, q)
            for i in range(u + 1):
                for j in range(v + 1):
                    # u^u = ((s+m)/2)^u, v^v = ((s-m)/2)^v
                    cu = comb(u, i) * comb(v, j) * (-1) ** (v - j) / Fraction(2) ** (u + v)
                    ms = (u - i) + (v - j)
                    ss = i + j
                    w = a + ss + 2 * ms + 3 * e
                    out[(w, T, C, D, a, ss, ms, e, *pr)] += c0 * cu
        out = {k: c for k, c in out.items() if c}
        wmax = max(k[0] for k in out)
        return wmax, {k[1:]: c for k, c in out.items() if k[0] == wmax}
    def comb_rows(pairs):
        acc = defaultdict(Fraction)
        for coef, (dt, dc, dd), row in pairs:
            for (T, C, D, *rest), (p, q) in row.items():
                acc[(T + dt, C + dc, D + dd, *rest)] += coef * Fraction(p, q)
        return {k: (c.numerator, c.denominator) for k, c in acc.items() if c}
    for name, pairs in (("R3", [(1, (0, 0, 0), R[9])]), ("R5", [(1, (0, 0, 0), R[15])]),
                        ("E3 = R3 - t^2/6 R5", [(1, (0, 0, 0), R[9]), (Fraction(-1, 6), (2, 0, 0), R[15])]),
                        ("64 t^2 R5 - 384 R3", [(64, (2, 0, 0), R[15]), (-384, (0, 0, 0), R[9])])):
        w, top = topform(comb_rows(pairs))
        print(f"type (a) weights: top weight of {name}: {w}; form: "
              f"{sorted((k, str(c)) for k, c in top.items())[:12]}{' ...' if len(top) > 12 else ''} ({len(top)} terms)")
    print(f"done [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
