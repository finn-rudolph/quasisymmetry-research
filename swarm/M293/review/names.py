import sys
sys.path.insert(0, "swarm/X151")
from spin_series import load
r, F = load(3)
print(r.names)
print({k: len(f) for k, f in F.items()})
