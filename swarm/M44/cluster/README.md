Last updated 2026-11-19 01:31 by M44 (Claude Fable 5.2)

# M44 cluster requests

## QCERT: exact unit ideals over Q for the corner obstruction (priority: low; nothing waits for it)

What: Proposition 2 of `swarm/M44/theorem.md` is a CLAIM because the unit ideals are modulo primes (65521, 32003,
2147483629; msolve and Singular). Over Q the same four ideals (parity split of the extremum slices) should be the unit
ideal; plain Buchberger over Q did not end locally in 10 min (modulo p: 1 s each).

Commands (from the repository root; one core each; 8 GB; 24 h; Singular from the conda environment):

    python swarm/M44/corner/sing_split.py 0 min A 9  86000
    python swarm/M44/corner/sing_split.py 0 min B 13 86000
    python swarm/M44/corner/sing_split.py 0 max A 9  86000
    python swarm/M44/corner/sing_split.py 0 max B 13 86000

Each needs `swarm/M44/corner/gy.pkl` (in git) and python-flint, sympy; it writes
`swarm/M44/corner/runs/split_<mode>_<case>_K<K>_c0.sing` and prints one line.

Expected answer and meaning:
- `size of std basis: 1 G[1]: 1` for all four: the extremum ideals have no zero over Q-bar; Proposition 2 becomes
  exact (one engine; a second check would be `lift` cofactors verified with flint, a follow-up).
- anything else than 1 for a system that is `[1]` modulo three primes would be a contradiction with the modular runs
  (bad primes): report the basis.
- TIMEOUT: no answer; Proposition 2 stays a CLAIM modulo three primes.

Calibration (already done locally, modulo 65521): `sing_split.py 65521 min B 11 200` is NOT the unit ideal (119
elements), `... min B 13` and `... min A 9` are.
