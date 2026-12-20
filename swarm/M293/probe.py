import sys
sys.path.insert(0, "swarm/X151")
from spin_series import *
r, F = load(3)
print(r.names)
for k, f in F.items():
    used = [r.names[i] for i, dg in enumerate(f.degrees()) if dg > 0]
    print(k, len(f), used)
