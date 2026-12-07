"""M152 referee: compare the type-(ii) coefficient equations of the checker (probe dump of check.py on
cert/curve_ii_full.json, from rows_jet.txt) with the referee's Singular derivation (type2_singular_jet.sing, also
from rows_jet.txt, own series code).  A first variant from rows_chart.txt differed coefficientwise, as it must (the
chart form differs from the jet form by multiples of the field residuals); it was dropped.  Exact: both are parsed (own parser) into one flint ring and compared polynomial by polynomial.
Usage: python compare_type2.py SINGULAR_OUT RESIDUAL_EQS_JSON
"""
import json, re, sys
from fractions import Fraction
from flint import fmpq, fmpq_mpoly_ctx

sing_out, chk_json = sys.argv[1], sys.argv[2]
chk = json.load(open(chk_json))
names = chk["vars"]
ctx = fmpq_mpoly_ctx.get(tuple(names), "lex")
idx = {n: i for i, n in enumerate(names)}
TERM = re.compile(r"\s*([+-]?)\s*([^+-]+)")


def parse(s):
    s = s.replace(" ", "")
    if s in ("0", ""):
        return ctx.constant(0)
    out = {}
    pos = 0
    while pos < len(s):
        m = TERM.match(s, pos)
        assert m and m.end() > pos, s[pos:pos + 40]
        sign = -1 if m.group(1) == "-" else 1
        co = Fraction(sign)
        ex = [0] * len(names)
        for f in m.group(2).split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                co *= Fraction(f)
            else:
                mm = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)(\^(\d+))?", f)
                assert mm, f
                ex[idx[mm.group(1)]] += int(mm.group(3) or 1)
        out[tuple(ex)] = out.get(tuple(ex), 0) + co
        pos = m.end()
    return ctx.from_dict({k: fmpq(v.numerator, v.denominator) for k, v in out.items() if v})


mine, vals = {}, {}
for line in open(sing_out):
    parts = line.split(" ", 3)
    if parts[0] == "RES":
        vals[parts[1]] = int(parts[2])
    elif parts[0] == "C":
        mine[f"{parts[1]}[{parts[2]}]"] = parts[3].strip()
# the field identities that hold by construction: all coefficients zero
for k, v in mine.items():
    if k.startswith("chk_"):
        assert v == "0", (k, v[:80])
print("field identities D(t)-D_t, D(c)-D_c, D(d)-D_d, D(u)-D_u: all", sum(k.startswith("chk_") for k in mine),
      "computed coefficients are 0")
same = diff = 0
missing = []
for k, s in chk["eqs"].items():
    if k not in mine:
        missing.append(k)
        continue
    a, b = parse(s), parse(mine[k])
    if a == b:
        same += 1
    else:
        diff += 1
        print("DIFFERENT:", k, len(a), len(b))
extra = [k for k in mine if not k.startswith("chk_") and k not in chk["eqs"]]
print(f"{same} equal, {diff} different, {len(missing)} not computed by the referee: {missing}")
print("referee coefficients beyond the checker's orders (not used):", len(extra))
print("nominal valuations (referee):", {k: v for k, v in vals.items() if not k.startswith('chk_')})
