"""M158: the polarized rows used by the fan (W30 = W12 + W21, W31 = W21 - W12; also H30, H40), rebuilt from ENGINE 2's
raw groups (scratch/M158/engine2_groups.pkl, written by `engine2.py raw`) with each raw row's gauge offset removed,
against engine 1's polarized groups (rows_exact.pkl).  The offset of each raw row is found against engine 1's raw rows
(rows_exact_raw.pkl).  Exact equality of the group dictionaries (factor 1) is required.
Usage: swarm/sw run M158 swarm/M158/fan/polar_check.py
"""
import pickle
import re
import sys
from fractions import Fraction as Fr

sys.path.insert(0, "swarm/M158/fan")
import fanlib as FL

POL = {"W30": [("L5_W12", 1), ("L5_W21", 1)], "W31": [("L5_W12", -1), ("L5_W21", 1)],
       "H30": [("L4_H03", 1), ("L4_H12", 1), ("L4_H21", 1), ("L4_H30", 1)]}
from math import comb


def polar(n, j, v):
    return sum(comb(j, i) * comb(n - j, v - i) * (-1) ** (v - i) for i in range(0, v + 1) if i <= j and v - i <= n - j)


for n in (3, 4):
    for v in (0,):
        POL[f"H{n}{v}"] = [(f"L{n+1}_H{j}{n-j}", polar(n, j, v)) for j in range(n + 1) if polar(n, j, v)]


def parse(s):
    s = s.replace(" ", "")
    tot = FL.CTX.constant(0)
    for sign, body in re.findall(r"([+-]?)([^+-]+)", s):
        co = Fr(-1 if sign == "-" else 1)
        m = FL.CTX.constant(1)
        for f in body.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                co *= Fr(f)
            else:
                mm = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)(\^(\d+))?", f)
                m = m * FL.G[mm.group(1)] ** int(mm.group(3) or 1)
        tot += m * FL.fmpq(co.numerator, co.denominator)
    return tot


E2 = pickle.load(open("scratch/M158/engine2_groups.pkl", "rb"))
E2 = {r: {k: parse(v) for k, v in d.items()} for r, d in E2.items()}
names_r, raw_r = FL.load_rows("scratch/M158/rows_exact_raw.pkl")
names_p, raw_p = FL.load_rows()


def nz(d):
    return {k: v for k, v in d.items() if v != 0}


offs = {}
for r, d2 in E2.items():
    g1 = nz(FL.groups_of(names_r, raw_r[r], "xz"))
    d2 = nz(d2)
    found = None
    for o in range(-8, 9):
        sh = {(k[0] - o,) + tuple(k[1:]): v for k, v in d2.items()}
        if sh == g1:
            found = o
            break
    offs[r] = found
    print(f"raw {r:7s}: offset {found}")
ok_all = True
for p, parts in POL.items():
    tot = {}
    for r, c in parts:
        for k, v in E2[r].items():
            kk = (k[0] - offs[r],) + tuple(k[1:])
            tot[kk] = tot.get(kk, FL.CTX.constant(0)) + v * c
    g1 = nz(FL.groups_of(names_p, raw_p[p], "xz"))
    ok = nz(tot) == g1
    ok_all &= ok
    print(f"polarized {p}: engine 2 (offsets removed) {len(nz(tot))} nonzero groups, engine 1 {len(g1)}: equal {ok}")
print("POLARIZED ROWS AGREE" if ok_all else "DISAGREEMENT")
