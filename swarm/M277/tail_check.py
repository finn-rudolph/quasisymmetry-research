"""M277. Sanity check of the generalised integrator of closed_certify2.py outside X31's parameter range:
its Arb enclosure of the 12 state variables at t = pi/2 against X31's independent mpmath Taylor integrator
(closure_mp.integrate) at 60 digits, with other step numbers and orders.

Run: swarm/sw run M277 swarm/M277/tail_check.py > swarm/M277/tail_check.txt
This catches a gross error in the tail bound or the recurrence; it does not prove the bound (the mpmath run has
about 55 correct digits, the enclosures have radius 1e-75).  Evidence level: numerical (to 1e-50).
"""
import importlib.util
import sys

import mpmath as mp
from flint import arb, ctx

sys.path.insert(0, "swarm/X31")
import closure_mp as CM

sys.argv = ["closed_certify2.py", "none"]
spec = importlib.util.spec_from_file_location("cc2", "swarm/M277/closed_certify2.py")
src = open("swarm/M277/closed_certify2.py").read()
src = src[: src.index("fam = sys.argv[1]")]  # definitions only, no jobs
cc2 = {}
exec(compile(src, "closed_certify2.py", "exec"), cc2)
ctx.dps = 100
mp.mp.dps = 60
ok = True
for name, a, b, rho in (("sm 1/4", "3.03841149186604173785201919416", "1.73634836846756944428312114702", "1.19516714394849470441674936563"),
                        ("sm 4/5 (largest a, rho)", "5.9100577446182645398", "2.1017961976882690243", "1.6213429675441575585298"),
                        ("ff 1/2", "1.4748987139829588203", "0.5614687695787030024", "0.92789495705758226906980"),
                        ("ff 2/3", "5.1595082015399278598", "0.8522058663850721123", "-0.62229500000000000000")):
    ya, tail = cc2["integrate"](arb(a), arb(b), arb(rho))
    ym = CM.integrate(mp.mpf(a), mp.mpf(b), mp.mpf(rho), mp.pi / 2, 24, 90)
    worst = max(abs(mp.mpf(ya[j].mid().str(70, radius=False)) - ym[j]) for j in range(12))
    rad = max(ya[j].rad() for j in range(36))
    good = worst < mp.mpf("1e-50")
    ok &= good
    print(f"{name}: a = {a[:8]}, b = {b[:8]}, rho = {rho[:8]}: max |Arb midpoint - mpmath| over 12 state variables = {mp.nstr(worst, 3)}; "
          f"largest Arb radius (36 components) = {rad.str(3)}; tail sum = {tail.str(3)}; {'PASS' if good else 'FAIL'}", flush=True)
print("ALL PASS" if ok else "SOME FAILED")
