"""First-test probe: size of X151's polar P4 reduction (flow A, B and residual R)."""
import sys, time
sys.path.insert(0, "swarm/X151")
t=time.time()
from polar import derive
r, fs = derive()
for name, val in fs.items():
    print(name, len(val), "terms", flush=True)
print("vars", r.names)
print("derivatives keys", list(r.derivatives))
print("time", round(time.time()-t,1))
