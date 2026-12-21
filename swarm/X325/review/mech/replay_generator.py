"""Referee: replay lean-pressure/gen/conic_fifth.py without writing the Lean file, and compare the bytes.

Run from the root:  swarm/sw run X325 swarm/X325/review/mech/replay_generator.py
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT), str(ROOT / "lean-pressure/gen")]
assert __debug__, "run with assertions enabled"

import conic_fifth  # noqa: E402

data = conic_fifth.generate().encode()
disk = conic_fifth.OUT.read_bytes()
print("generated", hashlib.sha256(data).hexdigest(), len(data), "bytes")
print("on disk  ", hashlib.sha256(disk).hexdigest(), len(disk), "bytes")
print("IDENTICAL" if data == disk else "DIFFERENT")
for key, den, terms in conic_fifth.polynomials():
    print(key, "denominator", den, "terms", len(terms))
sys.exit(0 if data == disk else 1)
