"""X84 algebraic_centre.md 'Varying ratio' with fewer rows: X84's own position_samples.py with the key set as a
parameter. Usage: census9.py SET N   (SET: three = H30, W30, W31; free = + H41..H44 (h_FFFF-free); N fibres from r=2).
The Bezout bound is the product of the three largest degrees of the polynomials used, so N = bound + 1 suffices."""
import sys
sys.path.insert(0, "/home/d92/Code/mhd/swarm/X84")
import position_samples as PS  # noqa: E402
import time

SETS = {"three": ("H30", "W30", "W31"), "free": ("H30", "W30", "W31", "H41", "H42", "H43", "H44")}
PS.keys = SETS[sys.argv[1]]
pp = PS.inputs()
print("set", sys.argv[1], "primitive degrees", [(k, int(p.total_degree())) for k, p in pp.items()], flush=True)
B = PS.count(pp)
print("component degree <=", B, flush=True)
n = int(sys.argv[2]) if len(sys.argv) > 2 else B+1
start = time.monotonic()
bad = 0
for lo in range(2, 2+n, 40):
    hi = min(lo+40, 2+n)
    got = PS.run(pp, lo, hi)
    bad += (hi-lo)-got
    print("elapsed seconds", round(time.monotonic()-start, 1), flush=True)
print("fibres", n, "with vdim != 2:", bad, "complete" if n >= B+1 and bad == 0 else "NOT a full census", flush=True)
