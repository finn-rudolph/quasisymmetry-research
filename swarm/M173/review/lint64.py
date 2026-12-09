"""M173 referee: a lint for the kernel hash pitfall in certificate data.

For each file given (Lean data files of (coefficient, code) terms, or JSON files of integers), collects the distinct
integer coefficients (and, for Lean files, the codes), and prints
  - how many are >= 2^64 in absolute value (only those can collide with a different value: smaller values have
    distinct low 64 bits),
  - the number of low-64-bit classes among them and the largest class,
  - the largest 2-adic valuation, and how many literals have valuation >= 32 (a product of two of them is 0 mod 2^64).
A class with many distinct literals, or many literals of 2-adic valuation >= 32 that get multiplied, is a warning sign:
every cached kernel term built from them hashes alike (swarm/M173/REVIEW.md, the hash pitfall).
usage: swarm/sw run M173 swarm/M173/review/lint64.py <file> [<file> ...]
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

TERM = re.compile(r"\(\s*(?:Int\.ofNat \(nat_lit (\d+)\)|Int\.negSucc \(nat_lit (\d+)\)|(-?\d+))\s*,\s*(?:nat_lit )?(\d+)\s*\)")


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1 if n else 0


def ints_of(path):
    p = Path(path)
    if p.suffix == ".json":
        out = []

        def walk(o):
            if isinstance(o, bool):
                return
            if isinstance(o, int):
                out.append(o)
            elif isinstance(o, list):
                for x in o:
                    walk(x)
            elif isinstance(o, dict):
                for x in o.values():
                    walk(x)
        walk(json.loads(p.read_text()))
        return out
    out, codes = [], []
    for m in TERM.finditer(p.read_text()):
        a, b, c, code = m.groups()
        out.append(int(a) if a is not None else (-int(b) - 1 if b is not None else int(c)))
        codes.append(int(code))
    CODES[path] = codes
    return out


CODES = {}


for path in sys.argv[1:]:
    vals = set(ints_of(path))
    big = [x for x in vals if abs(x) >= 2 ** 64]
    cl = Counter(abs(x) % 2 ** 64 for x in big)
    hi = [x for x in vals if x and v2(x) >= 32]
    print(f"{path}: {len(vals)} distinct coefficients, {len(big)} of them >= 2^64 in "
          f"{len(cl)} low-64 classes (largest {max(cl.values()) if cl else 0}); max 2-adic valuation "
          f"{max((v2(x) for x in vals if x), default=0)}; {len(hi)} with valuation >= 32")
    if CODES.get(path):
        cs = set(CODES[path])
        cb = [x for x in cs if x >= 2 ** 64]
        cc = Counter(x % 2 ** 64 for x in cb)
        print(f"    codes: {len(cs)} distinct, {len(cb)} >= 2^64 in {len(cc)} low-64 classes "
              f"(largest {max(cc.values()) if cc else 0})")
