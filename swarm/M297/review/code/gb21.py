"""M297. Is 21's divergent full-speed end (no pairs, integer series) consistent through order N?"""
import sys
sys.path.insert(0, "swarm/M297/review/code")
from local import make_ring, expand
from gb import test

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2
rows = sys.argv[2] if len(sys.argv) > 2 else "QCMNAB"
keep = sys.argv[3].split(",") if len(sys.argv) > 3 else None
R, G = make_ring(N)
S, eqs = expand(R, G, N, rows=rows)
eql = []
for s, ser in eqs.items():
    eql += [c for c in ser]
test(R, eql, label=f"21 N={N} rows={rows}", elim_keep=keep)
