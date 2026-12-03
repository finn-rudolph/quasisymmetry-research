"""M120 cluster-result referee (3 Dec): anchor lane/raw_i_m6.json (the stage-15 system with a = -2 s0 kept; ILINE6's
input) without its generator (sysgen7.py 6 a=free needs more than 1 GB). Own parser (not maccert's).
Each polynomial of raw_i_m6.json is restricted (a, b, g) -> (A g, B g, g) (or a -> 0 with b, g free) and compared,
polynomial by polynomial in file order and up to a non-zero rational constant, with groups 2-6 of a reference file
that the first review regenerated bit for bit with lane/sysgen7.py and reproduced with the second exporter:
  raw29.json (a = 0; b, g free), raw_i_m7_L111.json (a = b = g), raw_i_m7_L101.json (a = g, b = 0),
  raw_i_m7_Lm201.json (a = -2g, b = 0).
Usage: python3 restrict_i_m6.py RAW_I_M6 REF:A:B [REF:A:B ..]   (A, B rationals, or 'free' for b free with a = 0)"""
import json
import re
import sys
from fractions import Fraction


def parse(text, names):
    assert re.fullmatch(r"[0-9a-z+\-*/^]+", text), "unexpected character"
    pos = {v: i for i, v in enumerate(names)}
    out = {}
    for term in re.findall(r"[+-]?[^+-]+", text):
        c = Fraction(-1 if term[0] == "-" else 1)
        e = [0] * len(names)
        for fac in term.lstrip("+-").split("*"):
            if fac[0].isdigit():
                c *= Fraction(fac)
            else:
                v, _, x = fac.partition("^")
                e[pos[v]] += int(x) if x else 1
        out[tuple(e)] = out.get(tuple(e), 0) + c
    return {m: c for m, c in out.items() if c}


def as_named(p, names):
    return {tuple(sorted((names[i], x) for i, x in enumerate(m) if x)): c for m, c in p.items()}


src = json.load(open(sys.argv[1]))
sn = src["names"]
for spec in sys.argv[2:]:
    fn, A, B = spec.split(":")
    ref = json.load(open(fn))
    rn = ref["names"]
    ok = bad = 0
    for grp in sorted(src["groups"], key=int):
        S, R = src["groups"][grp], ref["groups"][grp]
        assert len(S) == len(R), (grp, len(S), len(R))
        for ts, tr in zip(S, R):
            p = as_named(parse(ts, sn), sn)
            r = {}
            for m, c in p.items():
                d = dict(m)
                ea, eb = d.pop("a", 0), d.pop("b", 0) if B != "free" else 0
                if A == "0" and B == "free":
                    if ea:
                        continue                                  # a = 0
                else:
                    c = c * Fraction(A) ** ea * Fraction(B) ** eb
                    d["g"] = d.get("g", 0) + ea + eb               # a = A g, b = B g
                key = tuple(sorted((v, x) for v, x in d.items() if x))
                r[key] = r.get(key, 0) + c
            r = {m: c for m, c in r.items() if c}
            q = as_named(parse(tr, rn), rn)
            if not r or set(r) != set(q):
                bad += 1
                continue
            m0 = next(iter(r))
            k = r[m0] / q[m0]
            if all(r[m] == k * q[m] for m in r):
                ok += 1
            else:
                bad += 1
    print(f"{sys.argv[1]} at (a, b) = ({A} g, {B}{' g' if B != 'free' else ''}) vs groups 2-6 of {fn}: "
          f"{ok} of {ok + bad} equal up to a non-zero constant; {bad} differ")
