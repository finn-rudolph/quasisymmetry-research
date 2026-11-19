Last updated 2026-11-19 09:16 by M52 (Claude Opus 5.5)

# M52 notes: (AX)(ii-a) first target, all (h0, g0), split symbolic core

Status: setting up; line runs of chart AN (subset) starting.

## Pipeline (files)
- `core.py` (= prior-art `core_iia_allow.py`, output to `work/`): stage-10 core over Q, restricted pivot order,
  guards g0, h0, 8h0 + g0. `swarm/sw run M52 swarm/M52/core.py 10 nr2` (45 s, 0.49 GB) ->
  `work/core_iia_L10_nr2_top_allow.json` (22 MB, not in git; sha256 f45b0a4a..., identical to the prior art's).
  Log `runs/core10_build.txt`. 27 polys in a2v..a6v, s1v, nr2, nr3.
- `chart.py`: mod p, specialise (--spec), drop a6v row, eliminate a4v, a5v (unit pivots nr2^k x guard monomials),
  split on L (factor of the a3v-coefficient of the smallest row E0, linear in s1v with unit coefficient):
  chart B (L = 0, s1v eliminated), A (a3v substituted), AN (no substitution, L in the inverse), N (no split).
  Options --maxdeg, --keep, --drop (subsets: a [1] stays sound), --at (specialise the finished chart at a point).
  Writes `work/<tag>.ms` via qslib.msolve.write_input (linted).
- `ptest.py` (point tests), `subset.py` (greedy minimal [1] subset at points).
- `prior/`: the prior-art scripts and logs (copied from the checker's scratchpad).

## Facts found
- No weighted homogeneity in the core (exponent-difference rank 9 of 10 variables; the free direction is a6v):
  no scaling reduces the plane to a line. (`work/wh.py`)
- g0 = 6, chart AN at points h0 = 3, 12345, 777: the full chart (23 polys) and the subset {3,4,12,16,18,21}
  (6 polys, line degrees 12, 16, 19, 20, 13, 20; E0 = #3) are [1]. (`subset.py`)

- Plane points (h0,g0) = (3,5), (1234,40000), (777,31): chart AN minimal [1] subset {4,8,12,16,18,21} (plane degrees
  17,14,20,21,14,21; full chart max 28); chart B minimal subset {3,4,12,18,21} (plane degrees 13,19,19,16,21; full 31).
- Core JSON: polys 0-11 are the stage-9 core (12), 12-26 the stage-10 additions; 22 is a small stage-10 row (480 terms).
- RUNNING 09:05: chart AN line g0 = 6, subset {3,4,12,16,18,21} (`work/lAN_g6_s6.ms`), -l 44 -m 300 -t 4, 1500 s.

## Next
- chart AN on g0 = 6 with the subset, -l 44 -m 300, 4 threads, 25 min; then h0 = 1; chart B subsets; plane.
