"""M120 referee (30 Nov): raw_m7.json (b, g free; not regenerated here: the generator needs 6 GB) restricted to a line
b = beta g must give, polynomial by polynomial and up to a non-zero constant, the line system that sysgen7.py
writes on that line (regenerated bit for bit on 29 Nov: raw_m7_bg.json, raw_m7_b-g4.json); and groups 2-6 of
raw_m7.json must be raw29.json's (regenerated bit for bit on 29 Nov).
Usage: python3 restrict_check.py RAW_M7 RAW29 LINEFILE:BETA [LINEFILE:BETA ..]"""
import json
import sys
from fractions import Fraction
sys.path.insert(0, "swarm/M120/lane")
import maccert  # noqa: E402  (only its parser)

full = json.load(open(sys.argv[1]))
n0 = full["names"]
r29 = json.load(open(sys.argv[2]))
same = all(full["groups"][g] == r29["groups"][g] for g in r29["groups"])
print(f"groups {sorted(r29['groups'], key=int)} of {sys.argv[1]} identical (as strings) to {sys.argv[2]}: {same}")
for spec in sys.argv[3:]:
    fn, beta = spec.rsplit(":", 1)
    beta = Fraction(beta)
    line = json.load(open(fn))
    n1 = line["names"]
    assert [v for v in n0 if v != "b"] == n1, (n0, n1)
    ib, ig = n0.index("b"), n0.index("g")
    ok = bad = 0
    for grp in sorted(full["groups"], key=int):
        A, B = full["groups"][grp], line["groups"][grp]
        assert len(A) == len(B)
        for ta, tb in zip(A, B):
            fa = maccert.parse(ta, n0)
            r = {}
            for m, c in fa.items():
                e = list(m)
                x = e.pop(ib)
                e[ig - 1] += x                           # b = beta g
                e = tuple(e)
                r[e] = r.get(e, 0) + c * beta ** x
            r = {m: c for m, c in r.items() if c}
            fb = maccert.parse(tb, n1)
            if set(r) != set(fb) or not r:
                bad += 1
                continue
            m0 = next(iter(r))
            q = r[m0] / fb[m0]
            if all(r[m] == q * fb[m] for m in r):
                ok += 1
            else:
                bad += 1
    print(f"{fn} (b = {beta} g): {ok} of {ok + bad} restricted polynomials equal up to a constant; {bad} differ")
