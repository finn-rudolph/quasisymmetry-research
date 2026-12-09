"""Compare the four serialized upper tables, including their scales, with M146 term by term."""
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "swarm/X91/review"))
sys.path.insert(0, str(ROOT / "swarm/M167/review"))
from decode_lean import factors
from decode_check import parse_poly

data = ROOT / "lean/QS/Data"
source = (ROOT / "swarm/M146/attach/rows/rows_chart.txt").read_text()
tables = (data / "CertA1Table.lean").read_text() + (data / "TStarRows8.lean").read_text()
chunks = dict(re.findall(r"def (\w+_terms\d+) : List \(ℤ × ℕ\) :=\s*\[(.*?)\]", tables, re.S))
term = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")

for name in ("R4_H13", "R5_H22", "R6_H31", "R7_H40"):
    expected = parse_poly(re.search(rf"poly {name}\s*=\s*([^;]+);", source)[1])
    info = re.search(rf"def {name} : TStar.TermTable where\s*scale := 1 / (\d+)\s*chunks := \[([^\]]+)\]", tables)
    denominator = int(info[1])
    actual = {}
    for chunk in info[2].split(","):
        body = chunks[chunk.strip()]
        assert re.fullmatch(r"[\s,]*", term.sub("", body)), f"unparsed term in {chunk}"
        for sign, magnitude, word in term.findall(body):
            exponents = [0] * 21
            for letter in factors(int(word)):
                if 7 <= letter < 10:
                    exponents[letter - 7] -= 1
                else:
                    exponents[letter if letter < 7 else letter - 3] += 1
            exponents = tuple(exponents)
            assert exponents not in actual, (name, exponents)
            coefficient = int(magnitude) if sign == "ofNat" else -1 - int(magnitude)
            actual[exponents] = Fraction(coefficient, denominator)
    assert actual == expected, f"{name} differs from rows_chart.txt"
    print(f"PASS {name}: {len(actual)} distinct Laurent terms, common scale 1/{denominator}")
