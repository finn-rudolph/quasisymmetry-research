"""M162-a: the all-positions second layer (q/allpos_line_*.txt, image on the radial line) against the line engine
(q/layer2_8_*.txt, X89 referee's indep_face Solver): every printed [z^m h] At_i must agree.
Usage: swarm/sw run M162 swarm/M162/q/allpos_vs_line.py
"""
import re
from pathlib import Path

import sympy as sp

base = Path(__file__).parent
for L in ("3_5", "2_3"):
    a, b = {}, {}
    for line in (base / f"layer2_8_{L}.txt").read_text().splitlines():
        m = re.match(r"\s+\[z\^(\d) h\] At(\d+) = (.*)", line)
        if m:
            a[(int(m.group(1)), int(m.group(2)))] = sp.sympify(m.group(3))
    for line in (base / f"allpos_line_{L}.txt").read_text().splitlines():
        m = re.match(r"line \(\d,\d\) \[z\^(\d) h\^1\] At(\d+) = (.*)", line)
        if m:
            b[(int(m.group(1)), int(m.group(2)))] = sp.sympify(m.group(3))
    keys = sorted(k for k in a)
    bad = [k for k in keys if sp.expand(a[k] - b.get(k, 0)) != 0]
    print(f"line {L}: {len(keys)} line-engine entries [z^m h] At_i compared; mismatches: {bad}")
