import sys
sys.path.insert(0, "swarm/X151")
from polar import derive
r, fs = derive()
for name, val in list(fs.items())+[(k,v) for k,v in r.derivatives.items()]:
    deg = val.degrees() if hasattr(val,'degrees') else None
    used = [s for s,d in zip(r.names, deg) if d>0] if deg is not None else None
    print(name, used)
