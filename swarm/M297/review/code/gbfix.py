"""M297. Consistency of 21's end with T (=t_0, g=T^2) fixed to a rational value: generic test."""
import sys
sys.path.insert(0, "swarm/M297/review/code")
from local import make_ring, expand
from gb import test
from flint import fmpq

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2
Tv = fmpq(*map(int, sys.argv[2].split("/"))) if len(sys.argv) > 2 else fmpq(2, 7)
nv = sys.argv[3] if len(sys.argv) > 3 else "sym"
R, G = make_ring(N)
S, eqs = expand(R, G, N, verbose=False)
names = R.names()
args = [G[nm] for nm in names]
args[names.index("T")] = R.constant(Tv)
if nv != "sym":
    args[names.index("n")] = R.constant(fmpq(int(nv)))
    args[names.index("h")] = R.constant(1 / fmpq(int(nv)))
eql = []
for s, ser in eqs.items():
    eql += [S.red(c.compose(*args)) for c in ser]
test(R, eql, label=f"21 N={N} T={Tv} n={nv}", timeout=600)
