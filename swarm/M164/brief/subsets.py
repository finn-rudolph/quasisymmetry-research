"""M164 first test: which subsets of the eight census polynomials already give the conic ideal over F_p(r), p=32003?
(timing and screening only; mod p is not a certificate).  Prints the minimal subsets found among sizes 2..4."""
import os; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # the repository root
import itertools, time
from qslib import singular
lines = [l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines()]
P = dict(lines)
conic = "u-r*v, z-(4*r^2+2)*v+2*r*(r^2+1), v^2-4*r*v+2*(r^2+1)"
good = []
for n in (2, 3, 4):
    for sub in itertools.combinations(P, n):
        if any(set(g) <= set(sub) for g in good):
            continue
        body = f"ring A=(32003,r),(u,v,z),dp; short=0; option(redSB); ideal I={','.join(P[k] for k in sub)}; ideal G=std(I); ideal C={conic}; C=std(C);\n"
        body += singular.emit("vdim", "vdim(G)") + singular.emit("eq", "size(reduce(C,G))==0")
        t = time.monotonic()
        out = singular.run(body, timeout=120, max_rss_gb=1.0)
        if not out.ok:
            print(sub, "NO ANSWER", out.summary()); continue
        print(sub, "vdim", out.values["vdim"], "conic ideal" if out.values["eq"] == "1" else "", round(time.monotonic()-t, 1), "s", flush=True)
        if out.values["eq"] == "1":
            good.append(sub)
print("minimal generating subsets mod p:", good)
