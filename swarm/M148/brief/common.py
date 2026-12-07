"""M148 brief writer: shared loader for the attached field and rows (swarm/M146/attach/rows/), with python-flint.

Chart ring RC: t ti c ci d di a u v e and the 14 constants (ti = 1/t etc.). parse() reads a file of
`poly NAME = ...;` lines into RC. Dchart(f) is the chart derivation D of the brief (field.txt).
"""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
ATT = ROOT / "swarm/M146/attach/rows"
PROF = ("dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG")
CH = ("t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e") + PROF
RC = fmpq_mpoly_ctx.get(CH)
IXC = {n: i for i, n in enumerate(CH)}
ROWS = ("R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")


def parse(path):
    out = {}
    for line in Path(path).read_text().splitlines():
        if line.startswith("//") or not line.strip():
            continue
        lhs, rhs = line.split(" = ", 1)
        acc = defaultdict(fmpq)
        s = rhs.rstrip(";").replace(" ", "")
        i = 0
        while i < len(s):
            j = i + 1
            while j < len(s) and s[j] not in "+-":
                j += 1
            tok, i = s[i:j], j
            co = Fraction(-1 if tok[0] == "-" else 1)
            ex = [0] * len(CH)
            for f in tok.lstrip("+-").split("*"):
                if f[0].isdigit():
                    co *= Fraction(f)
                else:
                    k, _, e = f.partition("^")
                    ex[IXC[k]] += int(e) if e else 1
            acc[tuple(ex)] += fmpq(co.numerator, co.denominator)
        out[lhs.replace("poly ", "").strip()] = RC.from_dict({k: v for k, v in acc.items() if v})
    return out


def normC(f):
    out = defaultdict(fmpq)
    pairs = ((IXC["t"], IXC["ti"]), (IXC["c"], IXC["ci"]), (IXC["d"], IXC["di"]))
    for ex, co in zip(f.monoms(), f.coeffs()):
        ex = list(ex)
        for i, j in pairs:
            m = min(ex[i], ex[j])
            ex[i] -= m
            ex[j] -= m
        out[tuple(ex)] += co
    return RC.from_dict({k: v for k, v in out.items() if v})


FIELD = parse(ATT / "field.txt")
ROWSC = parse(ATT / "rows_chart.txt")
_g = dict(zip(CH, RC.gens()))
_DER = {
    "t": FIELD["D_t"], "c": FIELD["D_c"], "d": FIELD["D_d"], "a": FIELD["D_a"], "u": FIELD["D_u"],
    "v": FIELD["D_v"], "e": FIELD["D_e"],
}
_DER["ti"] = normC(-_g["ti"] ** 2 * _DER["t"])
_DER["ci"] = normC(-_g["ci"] ** 2 * _DER["c"])
_DER["di"] = normC(-_g["di"] ** 2 * _DER["d"])


def Dchart(f):
    out = RC.constant(0)
    for n, val in _DER.items():
        df = f.derivative(IXC[n])
        if not df.is_zero():
            out += df * val
    return normC(out)


def xi4():
    """Xi_4 = R0 + hFFF (R0 contains hFFF only in the term -hFFF)."""
    return normC(ROWSC["R0_Xi"] + _g["hFFF"])


def compose_into(f, ctx, sub):
    """Substitute: sub maps every name of CH to an element of ctx (constants as ctx.constant)."""
    return f.compose(*[sub[n] for n in CH], ctx=ctx)
