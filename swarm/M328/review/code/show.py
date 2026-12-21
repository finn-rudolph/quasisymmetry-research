"""M328. Print Weil-restricted equations (T, n symbolic, over Q)."""
import sys
sys.path.insert(0, "swarm/M328/review/code")
from weil import load
R, E = load(sys.argv[1])
for l in sys.argv[2].split(","):
    print(l, ":", E.get(l, 0))
