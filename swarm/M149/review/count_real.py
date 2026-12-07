"""Count msolve's real roots of the lane's lin8.ms (variables z, mFGG, lGG, N, omF, mu) and list those with mu > 0, N > 0."""
import re, sys
from fractions import Fraction as Fr
txt = open(sys.argv[1]).read()
nums = re.findall(r"(-?\d+)(?:\s*/\s*2\^(\d+))?", txt.split("[[", 1)[1])
vals = [Fr(int(n), 2**int(e)) if e else Fr(int(n)) for n, e in nums]
# intervals: pairs; 6 variables per root
pairs = [(vals[i], vals[i+1]) for i in range(0, len(vals) - 1, 2)]
assert len(pairs) % 6 == 0, len(pairs)
roots = [pairs[i:i+6] for i in range(0, len(pairs), 6)]
print("real roots:", len(roots))
names = ["z", "mFGG", "lGG", "N", "omF", "mu"]
good = 0
for r in roots:
    mid = {n: float((lo + hi) / 2) for n, (lo, hi) in zip(names, r)}
    if mid["mu"] > 0 and mid["N"] > 0:
        good += 1
        print(f"  mu={mid['mu']:.9f} nu={mid['N']**0.5:.9f} omF={mid['omF']:.9f} lGG={mid['lGG']:.9f} mFGG={mid['mFGG']:.9f}"
              f"  (interval widths < {max(float(hi-lo) for lo,hi in r):.1e})")
print("with mu > 0 and N > 0:", good)
