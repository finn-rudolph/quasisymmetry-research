"""Reproduce X87's direct exporter at degrees 7 and 8 in M179 scratch."""
from hashlib import sha256
from pathlib import Path
import sys
from time import monotonic
import resource

sys.path.insert(0, "swarm/X87")
import fast_pole

fast_pole.SCRATCH = Path("swarm/M179/scratch")
for arg in sys.argv[1:] or [7, 8]:
    d = int(arg)
    start = monotonic()
    name = "review_fast_" + str(d)
    fast_pole.FastPole(d).compute(4, name)
    path = fast_pole.SCRATCH/(name + ".json")
    if d == 7:
        assert sha256(path.read_bytes()).hexdigest() == "c90354847b3f2e26fcda23d8f5ef6425c8c807e17c19a374f2b94f5c0e473a1f"
    print(f"d={d}, {monotonic()-start:.2f}s, peak KiB {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}", flush=True)
