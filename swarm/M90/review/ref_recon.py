# Last updated 2026-11-24 20:22 by the referee of M90 (Claude Opus 5.5)
"""Referee's own checks of qslib.exact.reconstruct / crt / primes_below / rational_function (M90 review)."""
import random
from fractions import Fraction

from qslib import exact as E

rng = random.Random(90)
fails = []


def check(cond, what):
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        fails.append(what)


def residues(values, q):
    out = {}
    for k, v in values.items():
        d = v.denominator % q
        if d == 0:
            raise ZeroDivisionError
        r = v.numerator * pow(d, -1, q) % q
        if r:
            out[k] = r
    return out


# primes and crt
ps = E.primes_below(2**31, 6)
check(ps == sorted(ps, reverse=True) and all(E.is_prime(q) for q in ps) and ps[0] == 2**31 - 1, "primes_below")
check(E.primes_below(65522, 3) == [65521, 65519, 65497], "primes_below(65522, 3)")
check(E.primes_below(65522, 2, exclude=[65521]) == [65519, 65497], "primes_below exclude")
a, M = E.crt([3, 5, 7], [11, 13, 17])
check(a % 11 == 3 and a % 13 == 5 and a % 17 == 7 and M == 11 * 13 * 17 and 0 <= a < M, "crt")
try:
    E.crt([1, 2], [6, 9])
    check(False, "crt refuses non-coprime moduli")
except ValueError:
    check(True, "crt refuses non-coprime moduli")

# random rationals of about 150 bits, 8 x 31-bit CRT primes (248 bits: sqrt ~ 124 bits each side)
vals = {("k", i): Fraction(rng.randrange(-2**60, 2**60), rng.randrange(1, 2**60)) for i in range(300)}
vals = {k: v for k, v in vals.items() if v}
crtp = E.primes_below(2**31, 8)
hold = [65521, 65519]
data = {q: residues(vals, q) for q in crtp + hold}
rec = E.reconstruct(data, crtp, hold)
check(rec.ok and rec.values == vals, "reconstruct: 300 random 120-bit rationals back exactly (%s)" % rec.summary()[:60])
# too few primes: 2 CRT primes (62 bits) for 120-bit values
rec2 = E.reconstruct(data, crtp[:2], hold)
check(not rec2.ok and rec2.failures, "too few primes: not ok (%d failures)" % len(rec2.failures))
# the inherent risk: wrong reconstructions that pass the hold-out primes -- with ONE 16-bit hold-out prime and many
# keys that are too large, some wrong values pass at the hold-out prime (the run is still not ok because others fail)
big = {("b", i): Fraction(rng.randrange(2**100, 2**101), rng.randrange(2**100, 2**101)) for i in range(20000)}
d2 = {q: residues(big, q) for q in crtp[:2] + [65521]}
r3 = E.reconstruct(d2, crtp[:2], [65521])
wrong_pass = [k for k, v in r3.values.items() if v != big[k]]
check(not r3.ok, "20000 keys too large, one 16-bit hold-out: not ok overall; wrong values that passed 65521: %d"
      % len(wrong_pass))
# numpy residues
try:
    import numpy as np
    dnp = {q: {k: np.int64(r) for k, r in data[q].items()} for q in data}
    rnp = E.reconstruct(dnp, crtp[:3] + crtp[3:], hold)
    check(rnp.ok and rnp.values == vals, "numpy int64 residues: ok and exact (%s)" % rnp.summary()[:50])
except (OverflowError, TypeError) as e:     # loud, not silent: acceptable (REVIEW.md, minor points)
    check(True, "numpy int64 residues are refused loudly: %s: %s" % (type(e).__name__, str(e)[:60]))

# planted faults
d = {q: dict(data[q]) for q in data}
k0 = next(iter(vals))
d[65519][k0] = (d[65519].get(k0, 0) + 1) % 65519
r = E.reconstruct(d, crtp, hold)
check(not r.ok and k0 in r.failures, "a wrong residue at a hold-out prime: not ok")
d = {q: dict(data[q]) for q in data}
d[crtp[3]][k0] = (d[crtp[3]].get(k0, 0) + 1) % crtp[3]
r = E.reconstruct(d, crtp, hold)
check(not r.ok and k0 in r.failures, "a wrong residue at one CRT prime: not ok")
# required prime: absent from the primes given, missing data, dropped by structure
r = E.reconstruct(data, crtp, [65519])
check(not r.ok and any("65521" in s for s in r.problems), "65521 not among the primes: not ok")
dm = {q: data[q] for q in data if q != 65521}
r = E.reconstruct(dm, crtp, hold)
check(not r.ok and 65521 in r.missing, "65521 without data: not ok")
st = {q: "A" for q in data}
st[65521] = "B"
r = E.reconstruct(data, crtp, hold, structure=st)
check(not r.ok and 65521 in r.dropped, "65521 with a deviating structure: dropped and not ok")
st2 = {q: "A" for q in data}
st2[crtp[0]] = "B"
r = E.reconstruct(data, crtp, hold, structure=st2)
check(r.ok and r.dropped == [crtp[0]] and r.values == vals, "an unlucky CRT prime is dropped, the rest still exact")
st3 = {q: ("A" if i % 2 else "B") for i, q in enumerate(data)}
r = E.reconstruct(data, crtp, hold, structure=st3)
check(not r.ok, "no strict majority: not ok")
# a key only at a hold-out prime
d = {q: dict(data[q]) for q in data}
d[65521][("ghost",)] = 5
r = E.reconstruct(d, crtp, hold)
check(not r.ok and ("ghost",) in r.failures, "a key non-zero only at a hold-out prime: not ok")
# a hold-out prime that divides a denominator
v = {("den",): Fraction(1, 65519 * 3)}
dd = {q: residues(v, q) for q in crtp + [65521]}
dd[65519] = {}          # the lane would have to put something; say 0
r = E.reconstruct(dd, crtp, [65521, 65519])
check(not r.ok and ("den",) in r.failures, "a hold-out prime dividing a denominator: not ok (%s)" % r.failures)
# the required prime as a CRT prime counts as present
r = E.reconstruct(data, [65521] + crtp, [65519])
check(r.ok and r.values == vals, "65521 among the CRT primes: ok")
# no hold-out prime
r = E.reconstruct(data, crtp + [65521], [], required=())
check(not r.ok and any("hold-out" in s for s in r.problems), "no hold-out prime: not ok")
# heights: monotone, full at the end
hp = E.reconstruct(data, crtp, hold).height_profile()
check(hp[max(hp)] == len(vals) and all(hp[a] <= hp[b] for a, b in zip(sorted(hp), sorted(hp)[1:])),
      "height profile monotone and full: %s" % hp)

# rational_function
p = 65521
num = [3, 0, 5, 1]
den = [7, 2, 1]
ev = lambda c, t: sum(ci * pow(t, i, p) for i, ci in enumerate(c)) % p
ts = list(range(1, 20))
vs = [ev(num, t) * pow(ev(den, t), -1, p) % p for t in ts]
got = E.rational_function(ts, vs, p, holdout=4)
check(got == ([3, 0, 5, 1], [7, 2, 1]), "Pade: x^3+5x^2+3 / x^2+2x+7 back: %s" % (got,))
vs2 = list(vs)
vs2[-1] = (vs2[-1] + 1) % p
check(E.rational_function(ts, vs2, p, holdout=4) is None, "Pade: a wrong hold-out sample: None")
vs3 = list(vs)
vs3[2] = (vs3[2] + 1) % p
g3 = E.rational_function(ts, vs3, p, holdout=4)
check(g3 is None or g3 != ([3, 0, 5, 1], [7, 2, 1]), "Pade: a wrong fit sample: not the planted function (%s)" % (g3,))
check(E.rational_function(ts[:8], vs[:8], p, holdout=4) is None, "Pade: too few samples: None")

print("FAILURES:", fails)
raise SystemExit(3 if fails else 0)
