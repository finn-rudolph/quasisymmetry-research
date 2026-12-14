"""M191: Nat literals of a Lean export (lean4export ndjson): count, largest, values >= 2^64, and low-64-bit
collisions (the kernel caches hash a Nat literal by its low 64 bits; rules: lean/README.md, Data).

usage: swarm/sw run <ID> swarm/M191/replay/lint_literals.py <export>
"""
import collections, json, sys

vals = []
with open(sys.argv[1]) as fh:
    for line in fh:
        if '"natVal"' in line:
            vals.append(int(json.loads(line)["natVal"]))
low = collections.Counter(v & (2**64 - 1) for v in vals)
big = [v for v in vals if v >= 2**64]
coll = sum(c - 1 for c in low.values() if c > 1)
print("Nat literals: %d distinct entries, largest %d (%d bits), >= 2^64: %d, low-64-bit collisions: %d"
      % (len(vals), max(vals), max(vals).bit_length(), len(big), coll))
