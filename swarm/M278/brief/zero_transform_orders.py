"""M278 brief: the linearised zero-transform vacuum test of zero_transform_vacuum.py at physical orders d = 1..5
(|B| through degree d, F through d + 1, div B through d - 1). Prints the kernel dimension per harmonic h."""
import sys
sys.path.insert(0, "swarm/M278/brief")
import zero_transform_vacuum as z

for d in range(1, 6):
    z.DEG, z.QS_DEG, z.DIV_DEG = d + 1, d, d - 1
    dims = []
    for h in range(1, 6):
        n, m, rk, ns, _ = z.kernel(h)
        dims.append(len(ns))
    print(f"order d = {d}: kernel dimension for h = 1..5: {dims}")
