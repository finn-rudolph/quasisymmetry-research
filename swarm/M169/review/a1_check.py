"""Referee check (re-checks of M169, 9 Dec): the table R4_H13 of lean/QS/Data/CertA1Table.lean is the row R4_H13 of
swarm/M146/attach/rows/rows_chart.txt (scale times numerator, word by word decoded); X91's frozen R0_Xi, R1_W12,
R3_H04 likewise. Own word decoder; the Singular-syntax parser of swarm/M167/review/decode_check.py (not laurent.py).

Run from the worktree root:  swarm/sw run M169 swarm/M169/review/a1_check.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M167/review"))
import decode_check as dc  # noqa: E402  (its parse_poly; variable order t c d a u v e, then the 14 constants)

NV = dc.NV


def tables(txt):
    chunks = {}
    for m in re.finditer(r"def (\w+) : List \(ℤ × ℕ\) :=\n\s*\[(.*?)\]\n", txt, re.S):
        body = m.group(2)
        terms = []
        for k, a, w in re.findall(r"\((Int\.ofNat|Int\.negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)", body):
            terms.append((int(a) if k == "Int.ofNat" else -int(a) - 1, int(w)))
        terms += [(int(a), int(w)) for a, w in re.findall(r"\((-?\d+), (\d+)\)", body)]
        chunks[m.group(1)] = terms
    out = {}
    for m in re.finditer(r"def (\w+) : (?:TStar\.)?TermTable where\n\s*scale := (-?\d+) / (\d+)\n\s*chunks := \[([^\]]*)\]",
                         txt, re.S):
        names = [x.strip() for x in m.group(4).replace("\n", " ").split(",") if x.strip()]
        out[m.group(1)] = (Fr(int(m.group(2)), int(m.group(3))), [t for n in names for t in chunks[n]])
    return out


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


def value(tab):
    scale, terms = tab
    out = {}
    for c, w in terms:
        e = word_exps(w)
        out[e] = out.get(e, 0) + scale * c
        if out[e] == 0:
            del out[e]
    return out


rows_txt = (ROOT / "swarm/M146/attach/rows/rows_chart.txt").read_text()
rows = {m.group(1): dc.parse_poly(m.group(2)) for m in re.finditer(r"poly (\w+)\s*=\s*([^;]*);", rows_txt)}
a1 = tables((ROOT / "lean/QS/Data/CertA1Table.lean").read_text())  # since 0caf34c (review A4); before: CertA1.lean
x91 = tables((ROOT / "lean/QS/Data/TStar4.lean").read_text())
ok = True
for name, tab in [("R4_H13", a1["R4_H13"]), ("R0_Xi", x91["R0_Xi"]), ("R1_W12", x91["R1_W12"]),
                  ("R3_H04", x91["R3_H04"])]:
    v = value(tab)
    same = v == rows[name]
    ok = ok and same
    print(("PASS " if same else "FAIL ") + f"{name}: table (scale {tab[0]}, {len(tab[1])} terms) = rows_chart.txt "
          f"({len(rows[name])} terms)")
print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
