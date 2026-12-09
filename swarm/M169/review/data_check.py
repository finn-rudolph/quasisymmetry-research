"""Referee check of M169's witness data against X91's frozen tables (own parser, own arithmetic; no laurent.py,
no certfmt.py).

Run from the worktree root:  swarm/sw run M169 swarm/M169/review/data_check.py
Reads lean/QS/Data/CertWitness.lean (M169) and lean/QS/Data/TStar4.lean (X91, frozen).

1. A1L2: sum of q_i X_i = 0 as polynomials in exponent tuples (no packed-code arithmetic), every digit sum < 256.
2. d30: each component F_j equals 512 * (X91's D_j) * beta / x_j (j = t, c, d) or 512 * D_j * beta (j >= 3), with
   beta = (tcd)^16, decoding X91's words letter by letter (t^-1 etc. as negative exponents).
3. d30_P is a rational multiple of a subset of X91's R1_W12 at depth 1 (beta * R1); d30_Q = beta^2 * sP * 512 * D(f)
   with f = d30_P / (beta sP), D the derivation of X91's D tables (computed here on Laurent exponent tuples).
4. r0 = beta * numerator(R0_Xi) of X91.
"""
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
W = (ROOT / "lean/QS/Data/CertWitness.lean").read_text()
T = (ROOT / "lean/QS/Data/TStar4.lean").read_text()
NV = 21


def lean_cpolys(txt):
    """name -> list of (int, int) from `def name : CPoly := [...]` and `List.flatten [a, b]`."""
    defs = {}
    for m in re.finditer(r"def (\w+) : CPoly :=\n\s*(\[.*?\])\n\n", txt + "\n\n", re.S):
        name, body = m.group(1), m.group(2)
        if body.startswith("[(") or body == "[]":
            terms = []
            for k, a, c in re.findall(r"\((Int\.ofNat|Int\.negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)", body):
                terms.append((int(a) if k == "Int.ofNat" else -int(a) - 1, int(c)))
            defs[name] = terms
    for m in re.finditer(r"def (\w+) : CPoly := List\.flatten \[([^\]]*)\]", txt):
        defs[m.group(1)] = [t for part in m.group(2).split(", ") for t in defs[part.strip()]]
    return defs


def digits(m):
    return tuple((m >> (8 * i)) & 255 for i in range(NV)) if m < 256 ** NV else None


def poly(terms):
    out = {}
    for c, m in terms:
        e = digits(m)
        assert e is not None
        out[e] = out.get(e, 0) + c
        if out[e] == 0:
            del out[e]
    return out


def pmul(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            out[e] = out.get(e, 0) + c1 * c2
            if out[e] == 0:
                del out[e]
    return out


def padd(p, q, s=1):
    out = dict(p)
    for e, c in q.items():
        out[e] = out.get(e, 0) + s * c
        if out[e] == 0:
            del out[e]
    return out


def tables(txt):
    """name -> (scale Fraction, [(coef, word)]) for X91's TermTables."""
    chunks = {}
    for m in re.finditer(r"def (\w+) : List \(ℤ × ℕ\) :=\n\s*\[(.*?)\]\n", txt, re.S):
        chunks[m.group(1)] = [(int(a), int(w)) for a, w in re.findall(r"\((-?\d+), (\d+)\)", m.group(2))]
    out = {}
    for m in re.finditer(r"def (\w+) : TermTable where\n\s*scale := (-?\d+) / (\d+)\n\s*chunks := \[([^\]]*)\]",
                         txt, re.S):
        names = [x.strip() for x in m.group(4).replace("\n", " ").split(",") if x.strip()]
        out[m.group(1)] = (F(int(m.group(2)), int(m.group(3))), [t for n in names for t in chunks[n]])
    return out


# X91's letters (TStarTerms.symbols): 0..6 t c d a u v eta; 7..9 ti ci di; 10..23 the 14 constants.
# Laurent exponent vector of a word: variable index as in chartVal (0..6 coordinates, 7..20 constants).
def word_exps(w):
    e = [0] * NV
    while w:
        n = w - 1
        letter = n % 24
        if letter < 7:
            e[letter] += 1
        elif letter < 10:
            e[letter - 7] -= 1
        else:
            e[letter - 3] += 1
        w = n // 24
    return tuple(e)


def table_laurent(tab, factor=1):
    scale, terms = tab
    out = {}
    for c, w in terms:
        e = word_exps(w)
        out[e] = out.get(e, 0) + F(c) * factor
        if out[e] == 0:
            del out[e]
    return out  # numerator * factor, Laurent exponents


def shift(p, s):
    return {tuple(a + b for a, b in zip(e, s)): c for e, c in p.items()}


BETA = (16, 16, 16) + (0,) * (NV - 3)
D = lean_cpolys(W)
X = tables(T)
ok = True


def report(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and cond


# 1. A1L2
pairs = [("a1l2_q%d" % i, "a1l2_X%d" % i) for i in range(4)]
tot = {}
maxsum = 0
for qn, xn in pairs:
    q, x = poly(D[qn]), poly(D[xn])
    for e1 in q:
        for e2 in x:
            maxsum = max(maxsum, max(a + b for a, b in zip(e1, e2)))
    tot = padd(tot, pmul(q, x))
report("A1L2: sum q_i X_i = 0 in exponent tuples (%d products, largest digit sum %d)"
       % (sum(len(D[a]) * len(D[b]) for a, b in pairs), maxsum), tot == {} and maxsum < 256)
ctl = {}
for qn, xn in [("a1l2_q0", "a1l2_X0c")] + pairs[1:]:
    ctl = padd(ctl, pmul(poly(D[qn]), poly(D[xn])))
report("A1L2 control: sum is nonzero (%d terms)" % len(ctl), ctl != {})

# 2. d30 components against X91's D tables
names = ["D_t", "D_c", "D_d", "D_a", "D_u", "D_v", "D_e"]
field = {}
for j, n in enumerate(names):
    scale, _ = X[n]
    field[j] = table_laurent(X[n], scale)          # D(x_j) as a Laurent polynomial (scale included)
    s = list(BETA)
    if j < 3:
        s[j] -= 1
    want = {e: c * 512 for e, c in shift(field[j], s).items()}
    have = {e: F(c) for e, c in poly(D["d30_F%d" % j]).items()}
    report("d30_F%d = 512 * %s * beta%s (%d terms; X91 scale %s)" % (j, n, " / x_%d" % j if j < 3 else "", len(have),
                                                                     scale), want == have)

# 3. d30_P against X91's R1_W12, d30_Q = beta^2 * 512 * sP * D(f)
P = {e: F(c) for e, c in poly(D["d30_P"]).items()}
r1 = shift(table_laurent(X["R1_W12"], X["R1_W12"][0]), BETA)  # beta * R1 (true scale)
ratios = {P[e] / r1[e] for e in P if e in r1}
report("d30_P is one rational multiple of %d terms of beta * R1_W12 (ratio %s)" % (len(P), ratios),
       all(e in r1 for e in P) and len(ratios) == 1)
sP = ratios.pop() if len(ratios) == 1 else None


def deriv(p, fld):
    """D(p) for a Laurent p, D(x_j) = fld[j] (j < 7), D(constants) = 0."""
    out = {}
    for e, c in p.items():
        for j in range(7):
            if e[j] == 0:
                continue
            e2 = list(e)
            e2[j] -= 1
            for e3, c3 in fld[j].items():
                ee = tuple(a + b for a, b in zip(e2, e3))
                out[ee] = out.get(ee, 0) + c * e[j] * c3
                if out[ee] == 0:
                    del out[ee]
    return out


f = shift(P, tuple(-b for b in BETA))                 # P / beta
Df = deriv(f, field)
want = {e: c * 512 for e, c in shift(Df, tuple(2 * b for b in BETA)).items()}
Q = {e: F(c) for e, c in poly(D["d30_Q"]).items()}
report("d30_Q = beta^2 * 512 * D(d30_P / beta), D from X91's tables (%d terms)" % len(Q), want == Q)
Qc = {e: F(c) for e, c in poly(D["d30_Qc"]).items()}
report("d30_Qc differs from it", want != Qc)

# 4. r0 against X91's R0_Xi numerator
r0 = {e: F(c) for e, c in poly(D["r0"]).items()}
num = shift(table_laurent(X["R0_Xi"]), BETA)
report("r0 = beta * numerator(R0_Xi) (%d terms)" % len(r0), r0 == num)

# 5. the carry control
carry = [([(1, 250)], [(1, 10)]), ([(-1, 0)], [(1, 260)])]
tot = {}
for q, x in carry:
    tot = padd(tot, pmul(poly(q), poly(x)))
report("carry control: x0^250 * x0^10 - x0^4 x1 != 0 (%s)" % sorted(tot.items()), tot != {})

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
