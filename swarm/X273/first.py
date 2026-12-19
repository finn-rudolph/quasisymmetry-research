"""Reproduce the first shifted fast minor in X242's exact quadratic order."""
import sys
sys.path[:0] = ["swarm/X242", "swarm/X242/review"]
import unified as u
from unified import det
det.present = u.inputs
a,eq,exc = det.setup(3)
mat = det.coeffs(a,eq)
roots = [det.coord(a,v) for v in exc]
print("exceptions",roots,flush=True)
f = u.normalized(mat,(20,21),roots,(37,25))
print("first fast minor residue terms",len(f.to_dict()),flush=True)
